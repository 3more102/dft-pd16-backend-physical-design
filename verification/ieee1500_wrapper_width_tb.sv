`timescale 1ns/1ps
module ieee1500_wrapper_width_tb;
    logic wrck = 0, wrst_n = 1, select_wir = 0;
    logic capture_wr = 0, shift_wr = 0, update_wr = 0, wsi = 0;
    logic [3:0] core_capture = 4'b1101;
    wire wso_1, wso_4, update_1;
    wire [3:0] update_4;

    ieee1500_wrapper_demo #(.WBR_W(1)) narrow (
        .core_capture(core_capture[0]), .wrapper_update(update_1), .wso(wso_1),
        .wrapper_extest(), .wrapper_intest(), .wrapper_sample(), .*
    );
    ieee1500_wrapper_demo #(.WBR_W(4)) wide (
        .wrapper_update(update_4), .wso(wso_4),
        .wrapper_extest(), .wrapper_intest(), .wrapper_sample(), .*
    );

    task automatic tick;
        #1 wrck = 1;
        #1 wrck = 0;
    endtask

    initial begin
        #1 wrst_n = 0;
        tick();
        wrst_n = 1;
        // Bypass after reset is a single serial stage for both widths.
        shift_wr = 1;
        wsi = 1;
        tick();
        if ({wso_1, wso_4} !== 2'b11) $fatal(1, "bypass shift failed");

        // Shift in EXTEST (0000), then select and capture the WBR.
        select_wir = 1;
        wsi = 0;
        repeat (4) tick();
        shift_wr = 0;
        update_wr = 1;
        tick();
        select_wir = 0;
        update_wr = 0;
        capture_wr = 1;
        tick();
        if ({wso_1, wso_4} !== 2'b11) $fatal(1, "WBR capture failed");

        capture_wr = 0;
        shift_wr = 1;
        wsi = 0;
        tick();
        if ({wso_1, wso_4} !== 2'b00) $fatal(1, "WBR shift of 0 failed");
        wsi = 1;
        tick();
        if ({wso_1, wso_4} !== 2'b11) $fatal(1, "WBR shift of 1 failed");
        shift_wr = 0;
        update_wr = 1;
        tick();
        if (update_1 !== 1'b1 || update_4 !== 4'b1011)
            $fatal(1, "WBR update did not preserve expected bits");
        $display("PASS: WBR widths 1 and 4, bypass/capture/shift/update");
        $finish;
    end
endmodule

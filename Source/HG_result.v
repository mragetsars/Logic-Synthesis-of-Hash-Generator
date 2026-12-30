module HG_result #(
    parameter integer WIDTH = 32,
    parameter integer WORD = WIDTH / 4
) (
    input wire [WORD-1:0] A, B, C, D,
    output wire [WIDTH-1:0] out
);
    assign out = {A, B, C, D};
endmodule

module RND_shift_register #(
    parameter           WIDTH = 8,
    parameter [WIDTH-1:0] INIT  = {WIDTH{1'b0}}
) (
    input  wire             clk,
    input  wire             rst,
    input  wire [WIDTH-1:0] seed,
    input  wire             fb,
    input  wire             init,
    input  wire             en,
    output wire [WIDTH-1:0] out
);
    wire [WIDTH:0] chain;
    assign chain[0] = fb;
    assign out = chain[WIDTH:1];

    genvar i;
    generate
        for (i = 0; i < WIDTH; i = i + 1) begin : stage
            CA3_reg bit_reg (
                .clk(clk), .rst(rst), .seed(seed[i]), .in(chain[i]),
                .init(init), .en_1(en), .en_2(1'b1), .out(chain[i+1])
            );
        end
    endgenerate
endmodule

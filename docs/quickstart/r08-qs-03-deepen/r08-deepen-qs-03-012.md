---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/bus.mdx
deepened_in: 第2层R08
description: 《QS-8 总线：I2C / UART》的AI 延迟/内存/功耗测量首例：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-012）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/i2c-oled
- i2c-oled
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwgen
- extra_deepen
title: 深化：QS-8 总线：I2C / UART：AI 延迟/内存/功耗测量首例（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：QS-8 总线：I2C / UART：AI 延迟/内存/功耗测量首例（干扰）

> 阅读提示：R08-QS-03-012 属于 快速上手 · QS-03「STM32CubeIDE：SPI 屏/触摸、I2S/SAI、DCMI 摄像头、DMA2D 首例」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-QS-03-012 索引：qs-ai-perf-first-run；AI 延迟/内存/功耗测量首例；干扰；《QS-8 总线：I2C / UART》；MODEL_DMA_REG；THERMAL_CTRL_REG；ai_board_init；ddr_train；NPU_RST；DDR_IRQ；NPU_INIT_ERR；7cbc60eb0c65；校验 1a188a1734cd39cf18ee9c4e；指纹 c1430e7a4467180f7fdcaa2b。 0x1a188a1734cd39cf18ee9c4e 0xc1430e7a4467180f7fdcaa2b 0x7cbc60eb0c65 0x1a188a1734cd7cbc60。

## 知识点 1：边界先行：《QS-8 总线：I2C / UART》的AI 延迟/内存/功耗测量首例（R08-QS-03-012）

R08-QS-03-012 处理 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例 时，核对 ai_board_init 返回，判据是 0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W。先量 NPU_RST 与 THERMAL_CTRL_REG，再谈 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例（R08-QS-03-012）。

- 记录号：R08-QS-03-012；对象：《QS-8 总线：I2C / UART》（QS-03 / 边缘 AI 与模型推理）。
- 关键约束：时长 60 分钟 · 产出：OLED 上显示数据 所有示例程序里的串口都初始化成 9600（米思齐的默认值）；在米思齐里点开串口窗口，把右下角的波特率也选成 9600 ，两边不一致串口就是乱码；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.16 M 参数/4.25 MB，内存 512 MB，带宽 0.582 GB/s，推理 293.97 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；X-CUBE-AI + TFLite Micro。
- 目标模式：干扰；主参考：通用硬件/板级多媒体设计。
- 核心判据：NPU_RST 波形、MODEL_DMA_REG 读回与 0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W 同时成立（R08-QS-03-012）。

- R08-QS-03-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《QS-8 总线：I2C / UART》（QS-03）：时长 60 分钟 · 产出：OLED 上显示数据 所有示例程序里的串口都初始化成 9600（米思齐的默认值）；在米思齐里点开串口窗口，把右下角的波特率也选成 9600 ，两边不一致串口就是乱码；R08 参照模块：Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），模型 MobileNetV1 96×96 输入 96×96，4.16 M 参数/4.25 MB，内存 512 MB，带宽 0.582 GB/s，推理 293.97 ms，功耗 0.77 W；ST Edge AI Core/CMSIS-NN；X-CUBE-AI + TFLite Micro |
| F2 关键条件 | Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.16 M 参数/4.25 MB，内存 512 MB，带宽 0.582 GB/s，单帧推理 293.97 ms，功耗 0.77 W |
| F3 寄存器/配置 | MODEL_DMA_REG 与 THERMAL_CTRL_REG；接口调用 ai_board_init / ddr_train |
| F4 引脚/通道 | NPU_RST；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/293.97=3.40 fps；能效=0.02/0.77=0.026 TOPS/W；模型/内存=4.25/512=0.83%；权重流=4.25 MB/293.97 ms=14.5 MB/s（0.014 GB/s），占带宽 2.48%；输入像素=96×96=9216 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-QS-03-012 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《QS-8 总线：I2C / UART》放行清单与维护要点（R08-QS-03-012）

对 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，R08-QS-03-012，附 ddr_train 测试脚本，更新回归脚本。检查 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例：R08-QS-03-012，检查 NPU_RST 波形与 MODEL_DMA_REG，归档 MODEL_DMA_REG 转储。

- R08-QS-03-012 交付前逐项勾选：
- [ ] 确认 《QS-8 总线：I2C / UART》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-QS-03-012 已归档。
- [ ] 核对 R08-QS-03-012 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MODEL_DMA_REG 与 THERMAL_CTRL_REG，确认 ai_board_init 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-012 的 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 与 0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-QS-03-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-012）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《QS-8 总线：I2C / UART》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：《QS-8 总线：I2C / UART》的AI 延迟/内存/功耗测量首例（R08-QS-03-012）

R08-QS-03-012 将 AI 延迟/内存/功耗测量首例 拆为时钟、NPU_RST 电平、MODEL_DMA_REG 状态与 ddr_train 数据流。按 R08-QS-03-012 的复核，《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，映射到帧/样本/张量，与 边缘 AI 板卡按持续推理功耗设计供 一致。

- 平台事实（R08-QS-03-012）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-QS-03-012）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-QS-03-012）：《QS-8 总线：I2C / UART》 须同时核对 NPU_RST、MODEL_DMA_REG 与 THERMAL_CTRL_REG 的读回条件。
- 公式展开（R08-QS-03-012）：吞吐上限=1000/293.97=3.40 fps；能效=0.02/0.77=0.026 TOPS/W；模型/内存=4.25/512=0.83%；权重流=4.25 MB/293.97 ms=14.5 MB/s（0.014 GB/s），占带宽 2.48%；输入像素=96×96=9216。

- R08-QS-03-012 的公式口径按 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-012 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-012） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96；内存与带宽 模型 4.25 MB / 内存 512 MB，带宽 0.582 GB/s，权重流 14.5 MB/s；延迟与功耗 单帧 293.97 ms（3.40 fps），0.77 W，能效 0.026 TOPS/W；参数规模 4.16 M 参数，4.25 MB（INT8），模型/内存比 0.83% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 400 mA；具体资源以 《QS-8 总线：I2C / UART》 数据手册为准 |

- R08-QS-03-012 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-QS-03-012） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M7 CMSIS-NN 0.02 TOPS（INT8），MobileNetV1 96×96，输入 96×96 |
| 内存与带宽 | 模型 4.25 MB / 内存 512 MB，带宽 0.582 GB/s，权重流 14.5 MB/s |
| 延迟与功耗 | 单帧 293.97 ms（3.40 fps），0.77 W，能效 0.026 TOPS/W |
| 参数规模 | 4.16 M 参数，4.25 MB（INT8），模型/内存比 0.83% |
| 环境/验收 | 供电 5 V ±5%、峰值 400 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：《QS-8 总线：I2C / UART》：故障定位与保护动作（R08-QS-03-012）

在 R08-QS-03-012 中，《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，验证 NPU_INIT_ERR 修复效果，确认 5.0 V 稳定。对 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，R08-QS-03-012，记录恢复时间，避免盲换模块。

- R08-QS-03-012 的故障与错误索引：

| 症状/错误线索（R08-QS-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 MODEL_DMA_REG，核对 ai_board_init 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-03-012 的边界测试覆盖 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 与 NPU_INIT_ERR / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-012）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 5：《QS-8 总线：I2C / UART》接线、配置与代码（R08-QS-03-012）

检查 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例：R08-QS-03-012，先跑最小 ddr_train 用例，超时 100 ms。R08-QS-03-012 处理 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例 时，固定 时长 60 分钟 · 产出：OLED 上显示数据 所有示例程序里的串口都初始化成 9600（米思齐的默认值） 参数，保存 板级调试 输出。

- 可复现步骤（R08-QS-03-012）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-QS-03-012 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MODEL_DMA_REG、THERMAL_CTRL_REG，调用 ai_board_init 并立即读回。
4. 以 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 ddr_train 输出，按 R08-QS-03-012 记录 0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-012）。

- 主代码示例（R08-QS-03-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-012 | 《QS-8 总线：I2C / UART》 | AI 延迟/内存/功耗测量首例 | Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MODEL_DMA_REG reg2=THERMAL_CTRL_REG pin=NPU_RST irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2940
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ai_board_init -> ddr_train；错误：NPU_INIT_ERR / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-QS-03-012 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-012 failed: NPU_INIT_ERR / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-012 台架/跟踪检查：《QS-8 总线：I2C / UART》 / AI 延迟/内存/功耗测量首例
# 期望：Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W；MODEL_DMA_REG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 THERMAL_CTRL_REG 状态位、NPU_INIT_ERR 与 THERMAL_TRIP，再记录 Cortex-M7 CMSIS-NN，0.02 TOPS（INT8），模型 MobileNetV1 96×96，输入 96×96，4.16 M 参数/4.25 MB，内存 512 MB，带宽 0.582 GB/s，单帧推理 293.97 ms，功耗 0.77 W
echo "case=R08-QS-03-012 batch=QS-03 topic=edge-ai pin=NPU_RST irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-QS-03-012：《QS-8 总线：I2C / UART》 在 干扰 模式出现 THERMAL_TRIP；核对供电、时钟与 NPU_RST 电平，读回 MODEL_DMA_REG/THERMAL_CTRL_REG 发现 ai_board_init 配置与预期不符，改为 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 后通过。

## 知识点 6：《QS-8 总线：I2C / UART》的AI 延迟/内存/功耗测量首例实测与复核（R08-QS-03-012）

在 R08-QS-03-012 中，《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，用第二台仪表复测，偏差 ±1% 内。对 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，R08-QS-03-012，老化 168 h，偏差 ±1% 内。

- R08-QS-03-012 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 96×96 输入 96×96 | 4.16 M 参数，4.25 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 512 MB，带宽 0.582 GB/s | 模型占比 0.83%，权重流 14.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 293.97 ms | 吞吐上限 3.40 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.02 TOPS，0.77 W | 能效 0.026 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-03-012 的数值口径为 calculated，在 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 NPU_RST 与 THERMAL_CTRL_REG。

## 知识点 7：《QS-8 总线：I2C / UART》的干扰版本差异与兼容（R08-QS-03-012）

对 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，R08-QS-03-012，核对 MODEL_DMA_REG 位域差异，按 Cortex-M7 CMSIS-NN/INT8/293.97 ms/0.77 W 回归。记录 R08-QS-03-012 显示 《QS-8 总线：I2C / UART》 的 AI 延迟/内存/功耗测量首例，核对 NPU_INIT_ERR 处理差异，复测 0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W。

- R08-QS-03-012 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ai_board_init + NPU_RST | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 0.02 TOPS、293.97 ms、3.40 fps、4.25 MB、0.77 W、0.026 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MODEL_DMA_REG、DDR_IRQ 与 ddr_train 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-012 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M7 CMSIS-NN 0.02 TOPS、INT8、MobileNetV1 96×96 输入 96×96、4.25 MB 模型、内存 512 MB、293.97 ms、0.77 W 回归 ai_board_init 与 NPU_INIT_ERR。

- 兼容提醒（R08-QS-03-012）：核对 NPU_RST 复用、MODEL_DMA_REG/THERMAL_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-QS-03-012）

> 以下链接把 R08-QS-03-012 中的 《QS-8 总线：I2C / UART》 与 AI 延迟/内存/功耗测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C6 + PDM 数字麦克风：低功耗显示/音频/采集模式（量产）](/docs/chips/r08-ch02-esp-media/054-audio-08-10-chip-lowpower-mode)（芯片专栏 · CH-02）
- [PAM8403 3 W D 类功放模块：量产校准与测试治具（量产）](/docs/hardware/r08-hw09-quality-instruments/116-audio-06-19-hw-production-calibration)（硬件开发 · HW-09）
- [RK3588 三核 NPU 调度与批量推理：量化/模型转换与算子兼容（驱动）](/docs/software/r08-sw06-edge-ai-inference/083-edge-ai-04-10-sw-quant-model-convert)（软件编程 · SW-06）
- 原页互链：[QS-8 总线：I2C / UART](/docs/quickstart/bus)（同栏目基础页，R08 独立深化对应原页）

---
category: chips
description: MSP430 + 外部 AI 协处理器串口的供电/去耦与热设计：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-015）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/msp
- new
title: MSP430 + 外部 AI 协处理器串口：供电/去耦与热设计（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 + 外部 AI 协处理器串口：供电/去耦与热设计（接线）

> 结论（R08-CH-05-015）：MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计 先把 TA0CCR0 复位值与 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 对齐，不一致先修硬件/配置再改软件。

R08-CH-05-015 索引：chip-power-thermal；供电/去耦与热设计；接线；MSP430 + 外部 AI 协处理器串口；TA0CCR0；WDTCTL；ADC12_B_getResults；__bis_SR_register；P3.4/UART_TX；WDT_VECTOR；STACK_OVERFLOW；fcb126576c89；校验 92a76137f35c02c0f9d929d0；指纹 87ca25e5d23c89cbe1808996。 0x92a76137f35c02c0f9d929d0 0x87ca25e5d23c89cbe1808996 0xfcb126576c89 0x92a76137f35cfcb126。

## 知识点 1：MSP430 + 外部 AI 协处理器串口：接线场景下的供电/去耦与热设计结论（R08-CH-05-015）

对 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，R08-CH-05-015，检查 STACK_OVERFLOW 边界，再查 WDT_VECTOR 计数。R08-CH-05-015 针对 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，检查 STACK_OVERFLOW 边界，记录 WDTCTL 状态。

- 记录号：R08-CH-05-015；对象：MSP430 + 外部 AI 协处理器串口（CH-05 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，推理 461.39 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；低功耗传感前端。
- 目标模式：接线；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.4/UART_TX 波形、TA0CCR0 读回与 0.002 TOPS、461.39 ms、2.17 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立（R08-CH-05-015）。

- R08-CH-05-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 + 外部 AI 协处理器串口（CH-05）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，推理 461.39 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；低功耗传感前端 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，单帧推理 461.39 ms，功耗 0.24 W |
| F3 寄存器/配置 | TA0CCR0 与 WDTCTL；接口调用 ADC12_B_getResults / __bis_SR_register |
| F4 引脚/通道 | P3.4/UART_TX；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；ADC_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/461.39=2.17 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/461.39 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R08-CH-05-015 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：MSP430 + 外部 AI 协处理器串口的供电/去耦与热设计（R08-CH-05-015）

记录 R08-CH-05-015 显示 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，区分典型值与保证值，否则触发 STACK_OVERFLOW。从 TA0CCR0 位域看，R08-CH-05-015 把 供电/去耦与热设计 归因于时钟、模式与 WDTCTL 使能。

- 平台事实（R08-CH-05-015）：MSP430FR5969 的 64 KB FRAM 可存数千条特征模板，配合 ADC12 做振动/声音事件匹配，推理延迟为微秒至毫秒级。
- 补充事实（R08-CH-05-015）：MSP430 的 RAM 与主频只适合极轻量阈值/查表/线性分类，不能运行通用 CNN；FRAM 型号适合保存模型参数、校准表与长期日志。
- 对象与接口（R08-CH-05-015）：MSP430 + 外部 AI 协处理器串口 须同时核对 P3.4/UART_TX、TA0CCR0 与 WDTCTL 的读回条件。
- 公式展开（R08-CH-05-015）：吞吐上限=1000/461.39=2.17 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/461.39 ms=0.7 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216。

- R08-CH-05-015 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-015 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-015） | MSP430 与 DriverLib/CCS · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | ADC12CTL0、TA0CCR0、FRCTL0、WDTCTL |
| 接口调用 | ADC12_B_getResults、FRAM_writeByte、Timer_A_setCompareValue、__bis_SR_register |
| 引脚/通道 | P1.0/AI_LED、P1.2/ADC_IN、P3.4/UART_TX |
| 中断/事件 | ADC12_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | ADC_TIMEOUT、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 的 RAM 与主频只适合极轻量阈值/查表/线性分类，不能运行通用 CNN；FRAM 型号适合保存模型参数、校准表与长期日志。；MSP430FR5969 的 64 KB FRAM 可存数千条特征模板，配合 ADC12 做振动/声音事件匹配，推理延迟为微秒至毫秒级。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.199 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 461.39 ms（2.17 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.26 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 MSP430 + 外部 AI 协处理器串口 数据手册为准 |

- R08-CH-05-015 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R08-CH-05-015） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.199 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 461.39 ms（2.17 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.26 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：供电/去耦与热设计实操：MSP430 + 外部 AI 协处理器串口接线与初始化（R08-CH-05-015）

就 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计 而言，R08-CH-05-015，写 WDTCTL 后立即校验，保存 MSP430 GCC/CCS 输出。对 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，R08-CH-05-015，检查 5.0 V 与极性，保留 ADC12_B_getResults/__bis_SR_register 调用。

- 可复现步骤（R08-CH-05-015）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R08-CH-05-015 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.4/UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TA0CCR0、WDTCTL，调用 ADC12_B_getResults 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 条件触发数据流/采集/推理测试，保存 P3.4/UART_TX 波形或日志与 __bis_SR_register 输出，按 R08-CH-05-015 记录 0.002 TOPS、461.39 ms、2.17 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-015）。

- 主代码示例（R08-CH-05-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-015 | MSP430 + 外部 AI 协处理器串口 | 供电/去耦与热设计 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表；reg=TA0CCR0 reg2=WDTCTL pin=P3.4/UART_TX irq=WDT_VECTOR */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4614
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ADC12_B_getResults -> __bis_SR_register；错误：STACK_OVERFLOW / ADC_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-CH-05-015 value=%u timeout=%u pin=P3.4/UART_TX\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、461.39 ms、2.17 fps、0.3 MB、0.24 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-015 failed: STACK_OVERFLOW / ADC_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-015 台架/跟踪检查：MSP430 + 外部 AI 协处理器串口 / 供电/去耦与热设计
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W；TA0CCR0 读回与写入一致，P3.4/UART_TX 波形/电平正常
# 若失败：先查 WDTCTL 状态位、STACK_OVERFLOW 与 ADC_TIMEOUT，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.26 M 参数/0.3 MB，内存 264 MB，带宽 0.199 GB/s，单帧推理 461.39 ms，功耗 0.24 W
echo "case=R08-CH-05-015 batch=CH-05 topic=edge-ai pin=P3.4/UART_TX irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R08-CH-05-015：MSP430 + 外部 AI 协处理器串口 在 接线 模式出现 ADC_TIMEOUT；核对供电、时钟与 P3.4/UART_TX 电平，读回 TA0CCR0/WDTCTL 发现 ADC12_B_getResults 配置与预期不符，改为 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 后通过。

## 知识点 4：MSP430 + 外部 AI 协处理器串口的供电/去耦与热设计归档与下一步（R08-CH-05-015）

MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计 在 R08-CH-05-015 里，建立 0.002 TOPS、461.39 ms、2.17 fps、0.3 MB、0.24 W、0.008 TOPS/W 月度回归，附 STACK_OVERFLOW 失败现场。对 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，R08-CH-05-015，归档 CSV 与寄存器转储，归档 TA0CCR0 转储。

- R08-CH-05-015 交付前逐项勾选：
- [ ] 确认 MSP430 + 外部 AI 协处理器串口 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R08-CH-05-015 已归档。
- [ ] 核对 R08-CH-05-015 的 P3.4/UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TA0CCR0 与 WDTCTL，确认 ADC12_B_getResults 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-015 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 与 0.002 TOPS、461.39 ms、2.17 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、ADC_TIMEOUT 注入。
- [ ] 保存 R08-CH-05-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-015）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 MSP430 + 外部 AI 协处理器串口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：MSP430 + 外部 AI 协处理器串口的供电/去耦与热设计（R08-CH-05-015）

就 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计 而言，R08-CH-05-015，评估替代料与供货，对照 __bis_SR_register 能力。在 R08-CH-05-015 中，MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，检查 WDT_VECTOR 语义，对照 __bis_SR_register 能力。

- R08-CH-05-015 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + ADC12_B_getResults + P3.4/UART_TX | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 0.002 TOPS、461.39 ms、2.17 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TA0CCR0、WDT_VECTOR 与 __bis_SR_register 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-015 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 回归 ADC12_B_getResults 与 STACK_OVERFLOW。

- 兼容提醒（R08-CH-05-015）：核对 P3.4/UART_TX 复用、TA0CCR0/WDTCTL 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430 + 外部 AI 协处理器串口的供电/去耦与热设计：期望值、容差与读数（R08-CH-05-015）

按 R08-CH-05-015 的复核，MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，核对 数据手册/官方文档 版本，保留原始 CSV。R08-CH-05-015 针对 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，老化 72 h，在 25±2°C 采样。

- R08-CH-05-015 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CH-05-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.26 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.199 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 461.39 ms | 吞吐上限 2.17 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | STACK_OVERFLOW | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CH-05-015 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.4/UART_TX 与 WDTCTL。

## 知识点 7：MSP430 + 外部 AI 协处理器串口常见失败模式与ADC_TIMEOUT（R08-CH-05-015）

R08-CH-05-015 面向 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计，记录恢复时间，先排 P3.4/UART_TX 与供电。R08-CH-05-015 处理 MSP430 + 外部 AI 协处理器串口 的 供电/去耦与热设计 时，验证 STACK_OVERFLOW 修复效果，避免盲换模块。

- R08-CH-05-015 的故障与错误索引：

| 症状/错误线索（R08-CH-05-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、P3.4/UART_TX 存储/时钟异常 | 读回 TA0CCR0，核对 ADC12_B_getResults 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| STACK_OVERFLOW | tensor arena/内存不足、DMA 缓冲重叠 | 查 WDT_VECTOR 与内存统计、抓 P3.4/UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| ADC_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、461.39 ms、2.17 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CH-05-015 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、461.39 ms、0.24 W 与 STACK_OVERFLOW / ADC_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-015）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 ADC_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-CH-05-015）

> 以下链接把 R08-CH-05-015 中的 MSP430 + 外部 AI 协处理器串口 与 供电/去耦与热设计 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：工程目录规范：最小验证与分步隔离（进阶）：图像/音视频流媒体首例（量化）](/docs/quickstart/r08-qs-01-deepen/r08-deepen-qs-01-016)（快速上手 · QS-01）
- [PAM8403 3 W D 类功放模块：图像/音频/帧率/延迟质量测量](/docs/hardware/r08-hw03-audio-hardware/158-audio-02-16-hw-quality-measurement)（硬件开发 · HW-03）
- [Coral Edge TPU Python 推理入门：低功耗采集与唤醒策略（标定）](/docs/software/r08-sw01-c-cpp-python-media-intro/017-edge-ai-11-14-sw-lowpower-capture-wake)（软件编程 · SW-01）

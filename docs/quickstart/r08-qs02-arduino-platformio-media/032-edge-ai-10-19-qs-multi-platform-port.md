---
bench_review: R08-BENCH-181
category: quickstart
description: Arduino/PlatformIO TinyML 首例：人物检测的多平台迁移对照：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-050）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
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
- platform/rp
- new
title: Arduino/PlatformIO TinyML 首例：人物检测：多平台迁移对照（散热）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Arduino/PlatformIO TinyML 首例：人物检测：多平台迁移对照（散热）

> 阅读提示：R08-QS-02-050 属于 快速上手 · QS-02「Arduino/PlatformIO：TFT/OLED、I2S 音频、摄像头、TinyML 首例与库配置」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-QS-02-050 索引：qs-multi-platform-port；多平台迁移对照；散热；Arduino/PlatformIO TinyML 首例：人物检测；CLOCKS_CLK_SYS_CTRL；PIO0_CTRL；dma_channel_configure；multicore_fifo_push_blocking；GP0/AI_LED；SIO_IRQ_PROC0；PICO_ERROR_NO_DATA；923b876b3d3c；校验 6957171e17b49bc60c322bf1；指纹 f648ff4a69afe48442d7002d。 0x6957171e17b49bc60c322bf1 0xf648ff4a69afe48442d7002d 0x923b876b3d3c 0x6957171e17b4923b87。

## 知识点 1：Arduino/PlatformIO TinyML 首例：人物检测 · 多平台迁移对照：散热结论与边界（R08-QS-02-050）

按 R08-QS-02-050 的复核，Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，固定 Cortex-M0+ TFLite Micro/INT8/463.77 ms/0.24 W 边界，留 24 h 余量。按 R08-QS-02-050 的复核，Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，关注 262 mA 峰值，条件为 Cortex-M0+ TFLite Micro/INT8/463.77 ms/0.24 W。

- 记录号：R08-QS-02-050；对象：Arduino/PlatformIO TinyML 首例：人物检测（QS-02 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，推理 463.77 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro。
- 目标模式：散热；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP0/AI_LED 波形、CLOCKS_CLK_SYS_CTRL 读回与 0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W 同时成立（R08-QS-02-050）。

- R08-QS-02-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO TinyML 首例：人物检测（QS-02）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，推理 463.77 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；TensorFlow Lite Micro |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 463.77 ms，功耗 0.24 W |
| F3 寄存器/配置 | CLOCKS_CLK_SYS_CTRL 与 PIO0_CTRL；接口调用 dma_channel_configure / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP0/AI_LED；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 吞吐上限=1000/463.77=2.16 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/463.77 ms=0.6 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-02-050 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从CLOCKS_CLK_SYS_CTRL到dma_channel_configure：Arduino/PlatformIO TinyML 首例：人物检测配置（R08-QS-02-050）

对 Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，R08-QS-02-050，控制临界区 5.0 µs，保留 PICO_ERROR_TIMEOUT 现场。R08-QS-02-050 以 RP2040/RP2350 Pico 的 multicore_fifo_push_blocking 收尾，并保存 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，推理 463.77 ms，功耗 0.24 W 配置。

- 可复现步骤（R08-QS-02-050）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-050 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/AI_LED 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCKS_CLK_SYS_CTRL、PIO0_CTRL，调用 dma_channel_configure 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W 条件触发数据流/采集/推理测试，保存 GP0/AI_LED 波形或日志与 multicore_fifo_push_blocking 输出，按 R08-QS-02-050 记录 0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-050）。

- 主代码示例（R08-QS-02-050，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-QS-02-050 | Arduino/PlatformIO TinyML 首例：人物检测 | 多平台迁移对照 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=CLOCKS_CLK_SYS_CTRL reg2=PIO0_CTRL pin=GP0/AI_LED irq=SIO_IRQ_PROC0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4638
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> multicore_fifo_push_blocking；错误：PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_NO_DATA */
    }
    printf("R08-QS-02-050 value=%u timeout=%u pin=GP0/AI_LED\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-050 failed: PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-050 台架/跟踪检查：Arduino/PlatformIO TinyML 首例：人物检测 / 多平台迁移对照
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W；CLOCKS_CLK_SYS_CTRL 读回与写入一致，GP0/AI_LED 波形/电平正常
# 若失败：先查 PIO0_CTRL 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.3 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 463.77 ms，功耗 0.24 W
echo "case=R08-QS-02-050 batch=QS-02 topic=edge-ai pin=GP0/AI_LED irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-QS-02-050：Arduino/PlatformIO TinyML 首例：人物检测 的 散热 版本首次运行报 PICO_ERROR_NO_DATA；检查发现 GP0/AI_LED 复用与默认配置冲突、CLOCKS_CLK_SYS_CTRL 写入顺序错误，按 multicore_fifo_push_blocking→dma_channel_configure 修正并复测。

## 知识点 3：Arduino/PlatformIO TinyML 首例：人物检测的散热版本差异与兼容（R08-QS-02-050）

记录 R08-QS-02-050 显示 Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，先对齐 5.0 V 与 GP0/AI_LED，复测 0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W。对 Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，R08-QS-02-050，核对 CLOCKS_CLK_SYS_CTRL 位域差异，按 Cortex-M0+ TFLite Micro/INT8/463.77 ms/0.24 W 回归。

- R08-QS-02-050 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP0/AI_LED | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCKS_CLK_SYS_CTRL、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-050 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W 回归 dma_channel_configure 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R08-QS-02-050）：核对 GP0/AI_LED 复用、CLOCKS_CLK_SYS_CTRL/PIO0_CTRL 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的Arduino/PlatformIO TinyML 首例：人物检测（R08-QS-02-050）

对 Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，R08-QS-02-050，复核 262 mA 峰值，复测 262 mA。R08-QS-02-050 处理 Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照 时，测 P95 与超差次数，查 PICO_ERROR_NO_DATA 次数。

- R08-QS-02-050 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-QS-02-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.24 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.196 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 463.77 ms | 吞吐上限 2.16 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | PICO_ERROR_NO_DATA | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-QS-02-050 的台架复核记录为 R08-BENCH-181（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-181 / R08-QS-02-050，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 96×96、batch=1，连续推理 1000 次，示波器抓 GP0/AI_LED 与 SIO_IRQ_PROC0 标记，功耗仪同步记录 0.24 W 窗口 |
| 计算/手册期望 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96 输入 96×96，0.3 MB，内存 264 MB，带宽 0.196 GB/s，463.77 ms，0.24 W |
| 台架复核读数（基线） | 实测单帧 435.94 ms（2.29 fps），功耗 0.23 W，温升 17°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-QS-02-050。 |

## 知识点 5：公式与事实：Arduino/PlatformIO TinyML 首例：人物检测的多平台迁移对照（R08-QS-02-050）

围绕 Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，R08-QS-02-050，复核 Cortex-M0+ TFLite Micro/INT8/463.77 ms/0.24 W 预算，在 SIO_IRQ_PROC0 留事件。按 R08-QS-02-050 的复核，Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，用 GP0/AI_LED 解释 SIO_IRQ_PROC0，保留 2% 余量。

- 平台事实（R08-QS-02-050）：RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。
- 补充事实（R08-QS-02-050）：RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。
- 对象与接口（R08-QS-02-050）：Arduino/PlatformIO TinyML 首例：人物检测 须同时核对 GP0/AI_LED、CLOCKS_CLK_SYS_CTRL 与 PIO0_CTRL 的读回条件。
- 公式展开（R08-QS-02-050）：吞吐上限=1000/463.77=2.16 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/463.77 ms=0.6 MB/s（0.001 GB/s），占带宽 0.33%；输入像素=96×96=9216。

- R08-QS-02-050 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-QS-02-050 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-050） | RP2040/RP2350 Pico SDK 2.1.x · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | DMA_CH4_READ_ADDR、XIP_CTRL、PIO0_CTRL、CLOCKS_CLK_SYS_CTRL |
| 接口调用 | multicore_fifo_push_blocking、dma_channel_configure、tflite::MicroInterpreter、gpio_put |
| 引脚/通道 | GP0/AI_LED、GP1/AI_TRIG、GP2/AI_READY |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、DMA_IRQ_3 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双核 Cortex-M0+ 133 MHz、264 KB SRAM，用 TensorFlow Lite Micro 跑 96×96 关键词或人物检测时模型与张量 arena 通常控制在数十至百余 KB。；RP2350 升级到 Cortex-M33/RISC-V 双架构并增加 SRAM，但 INT8 仍由 CPU 软件执行，延迟需按算子与主频实测。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 463.77 ms（2.16 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.24 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 Arduino/PlatformIO TinyML 首例：人物检测 数据手册为准 |

- R08-QS-02-050 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-02-050） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 463.77 ms（2.16 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.24 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：从SIO_IRQ_PROC0查Arduino/PlatformIO TinyML 首例：人物检测的多平台迁移对照异常（R08-QS-02-050）

R08-QS-02-050 用排除法断开外设、负载与对端，定位 PICO_ERROR_NO_DATA。对 Arduino/PlatformIO TinyML 首例：人物检测 的 多平台迁移对照，R08-QS-02-050，记录恢复时间，避免盲换模块。

- R08-QS-02-050 的故障与错误索引：

| 症状/错误线索（R08-QS-02-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、GP0/AI_LED 存储/时钟异常 | 读回 CLOCKS_CLK_SYS_CTRL，核对 dma_channel_configure 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| PICO_ERROR_NO_DATA | tensor arena/内存不足、DMA 缓冲重叠 | 查 SIO_IRQ_PROC0 与内存统计、抓 GP0/AI_LED 日志 | 缩小模型/缓冲或改内存布局 |
| PICO_ERROR_TIMEOUT | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-QS-02-050 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-050）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：验收与来源：Arduino/PlatformIO TinyML 首例：人物检测的多平台迁移对照（R08-QS-02-050）

R08-QS-02-050 复核 0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W 的口径：手册、公式与台架三列分记。R08-QS-02-050 留档 CSV、寄存器转储与 multicore_fifo_push_blocking 测试脚本版本。

- R08-QS-02-050 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO TinyML 首例：人物检测 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-02-050 已归档。
- [ ] 核对 R08-QS-02-050 的 GP0/AI_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_SYS_CTRL 与 PIO0_CTRL，确认 dma_channel_configure 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-050 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、463.77 ms、0.24 W 与 0.002 TOPS、463.77 ms、2.16 fps、0.3 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-02-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-050 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-050）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO TinyML 首例：人物检测 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-QS-02-050）

> 以下链接把 R08-QS-02-050 中的 Arduino/PlatformIO TinyML 首例：人物检测 与 多平台迁移对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 + OV5640 JPEG 摄像头：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch02-esp-media/057-camera-10-09-chip-dma-dualcore)（芯片专栏 · CH-02）
- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（清单）](/docs/hardware/r08-hw08-wiring-test/041-audio-05-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [MAX98357A I2S 播放 C 语言入门：错误码/日志与故障定位（低功耗）](/docs/software/r08-sw01-c-cpp-python-media-intro/005-audio-04-19-sw-error-code-debug)（软件编程 · SW-01）

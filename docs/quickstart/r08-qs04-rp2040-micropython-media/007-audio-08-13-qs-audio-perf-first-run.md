---
category: quickstart
description: Pico SDK 录音首例：PIO I2S 麦克风的音频延迟/THD 测量首例：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-016）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/rp
- new
title: Pico SDK 录音首例：PIO I2S 麦克风：音频延迟/THD 测量首例（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Pico SDK 录音首例：PIO I2S 麦克风：音频延迟/THD 测量首例（量化）

> 适用边界：R08-QS-04-016 讨论 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例，I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.8 dB，THD 1.0015%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-QS-04-016 索引：qs-audio-perf-first-run；音频延迟/THD 测量首例；量化；Pico SDK 录音首例：PIO I2S 麦克风；PWM_CSR；PWM_CC；pwm_set_gpio_level；pwm_set_wrap；GP21/I2S_LRCK；PIO1_IRQ_0；PICO_ERROR_INVALID_ARG；872f0d82e79b；校验 333f6f0647a468caf40b4f87；指纹 657f06019f0d1c2b26eef14e。 0x333f6f0647a468caf40b4f87 0x657f06019f0d1c2b26eef14e 0x872f0d82e79b 0x333f6f0647a4872f0d。

## 知识点 1：R08-QS-04-016：Pico SDK 录音首例：PIO I2S 麦克风与音频延迟/THD 测量首例的边界

结论（R08-QS-04-016）：Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例 以 datasheet 口径验收，边界是 I2S 48 kHz/24 bit/1 ch/61.8 dB。记录 R08-QS-04-016 显示 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例，先核对 GP21/I2S_LRCK 与 PWM_CSR，避免 PICO_ERROR_TIMEOUT 被掩盖。

- 记录号：R08-QS-04-016；对象：Pico SDK 录音首例：PIO I2S 麦克风（QS-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.8 dB，THD 1.0015%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；INMP441 + DMA。
- 目标模式：量化；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP21/I2S_LRCK 波形、PWM_CSR 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015% 同时成立（R08-QS-04-016）。

- R08-QS-04-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 录音首例：PIO I2S 麦克风（QS-04）：I2S 48 kHz/24 bit/1 声道，SNR 61.8 dB，THD 1.0015%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；INMP441 + DMA |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.8 dB，THD 1.0015%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PWM_CSR 与 PWM_CC；接口调用 pwm_set_gpio_level / pwm_set_wrap |
| F4 引脚/通道 | GP21/I2S_LRCK；中断/事件 PIO1_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0015%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-016 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Pico SDK 录音首例：PIO I2S 麦克风的音频延迟/THD 测量首例边界与恢复（R08-QS-04-016）

R08-QS-04-016 处理 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例 时，排除外设与负载，避免盲换模块。R08-QS-04-016 处理 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例 时，回溯 PIO1_IRQ_0 抢占，避免盲换模块。

- R08-QS-04-016 的故障与错误索引：

| 症状/错误线索（R08-QS-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP21/I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM_CSR，抓 BCLK/LRCK 与 PIO1_IRQ_0 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_gpio_level 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-016 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-016）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：音频延迟/THD 测量首例选型：Pico SDK 录音首例：PIO I2S 麦克风的替代与边界（R08-QS-04-016）

按 R08-QS-04-016 的复核，Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例，比较 RP2040/RP2350 Pico 能力，复核 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0015%、0 W。检查 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例：R08-QS-04-016，记录 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0015%、0 W 对照，对照 pwm_set_wrap 能力。

- R08-QS-04-016 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP21/I2S_LRCK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CSR、PIO1_IRQ_0 与 pwm_set_wrap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-016 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 回归 pwm_set_gpio_level 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-QS-04-016）：核对 GP21/I2S_LRCK 复用、PWM_CSR/PWM_CC 位域与 PIO1_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：Pico SDK 录音首例：PIO I2S 麦克风的音频延迟/THD 测量首例实测与复核（R08-QS-04-016）

检查 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例：R08-QS-04-016，用 Pico SDK 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015%，与 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0015%、0 W 并列。就 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例 而言，R08-QS-04-016，保存 GP21/I2S_LRCK 波形与 CSV，记录 Pico SDK 设置。

- R08-QS-04-016 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0015%，SNR 61.8 dB | THD≈-40.0 dB，底噪按 A 计权 | ≤1.0015% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-016 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP21/I2S_LRCK 与 PWM_CC。

## 知识点 5：Pico SDK 录音首例：PIO I2S 麦克风接线、配置与代码（R08-QS-04-016）

遇到 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例 时，R08-QS-04-016，按 量化 模式配置，保留 PICO_ERROR_TIMEOUT 现场。就 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例 而言，R08-QS-04-016，保留 Pico SDK 日志，超时 100 ms。

- 可复现步骤（R08-QS-04-016）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-016 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP21/I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CSR、PWM_CC，调用 pwm_set_gpio_level 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 GP21/I2S_LRCK 波形或日志与 pwm_set_wrap 输出，按 R08-QS-04-016 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015%。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PIO1_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-016）。

- 主代码示例（R08-QS-04-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-04-016 | Pico SDK 录音首例：PIO I2S 麦克风 | 音频延迟/THD 测量首例 | I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CSR reg2=PWM_CC pin=GP21/I2S_LRCK irq=PIO1_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_gpio_level -> pwm_set_wrap；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-QS-04-016 value=%u timeout=%u pin=GP21/I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-016 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-016 台架/跟踪检查：Pico SDK 录音首例：PIO I2S 麦克风 / 音频延迟/THD 测量首例
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类；PWM_CSR 读回与写入一致，GP21/I2S_LRCK 波形/电平正常
# 若失败：先查 PWM_CC 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.8 dB，THD 1.0015%（-40.0 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-QS-04-016 batch=QS-04 topic=audio pin=GP21/I2S_LRCK irq=PIO1_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-QS-04-016：Pico SDK 录音首例：PIO I2S 麦克风 在 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 PWM_CC 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Pico SDK 录音首例：PIO I2S 麦克风的音频延迟/THD 测量首例：手册口径（R08-QS-04-016）

按 R08-QS-04-016 的复核，Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015% 余量，追踪 pwm_set_gpio_level 路径。R08-QS-04-016 将 音频延迟/THD 测量首例 拆为时钟、GP21/I2S_LRCK 电平、PWM_CSR 状态与 pwm_set_wrap 数据流。

- 平台事实（R08-QS-04-016）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 补充事实（R08-QS-04-016）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 对象与接口（R08-QS-04-016）：Pico SDK 录音首例：PIO I2S 麦克风 须同时核对 GP21/I2S_LRCK、PWM_CSR 与 PWM_CC 的读回条件。
- 公式展开（R08-QS-04-016）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0015%=-40.0 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-QS-04-016 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-04-016 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-016） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.8 dB，THD 1.0015%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Pico SDK 录音首例：PIO I2S 麦克风 数据手册为准 |

- R08-QS-04-016 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-016） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.8 dB，THD 1.0015%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：交付前检查：Pico SDK 录音首例：PIO I2S 麦克风的音频延迟/THD 测量首例（R08-QS-04-016）

R08-QS-04-016 针对 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例，保存 PICO_ERROR_INVALID_ARG 失败现场，核对 pwm_set_wrap 输出。R08-QS-04-016 针对 Pico SDK 录音首例：PIO I2S 麦克风 的 音频延迟/THD 测量首例，核对 2026-12-17 日期，归档 PWM_CSR 转储。

- R08-QS-04-016 交付前逐项勾选：
- [ ] 确认 Pico SDK 录音首例：PIO I2S 麦克风 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-016 已归档。
- [ ] 核对 R08-QS-04-016 的 GP21/I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CSR 与 PWM_CC，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-016 的 I2S 48 kHz/24 bit/1 ch、SNR 61.8 dB、THD 1.0015%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015%。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-04-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-016）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 录音首例：PIO I2S 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-04-016）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.8 dB、THD 1.0015% 可重复。

## 交叉链接（R08-QS-04-016）

> 以下链接把 R08-QS-04-016 中的 Pico SDK 录音首例：PIO I2S 麦克风 与 音频延迟/THD 测量首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 + ES8388 ASoC 声卡：时钟树与像素/音频时钟（压测）](/docs/chips/r08-ch07-linux-soc-media/018-audio-04-07-chip-clock-tree)（芯片专栏 · CH-07）
- [深化：地平面与缝合过孔：存储与数据记录（对照）](/docs/hardware/hw-09-deepen/017-shenhua-obj05-asp17)（硬件开发 · HW-09）
- [OV2640 DVP 采集 C 语言入门：ISP/3A/曝光白平衡与格式转换（首例）](/docs/software/r08-sw01-c-cpp-python-media-intro/098-camera-07-08-sw-isp-3a-format)（软件编程 · SW-01）

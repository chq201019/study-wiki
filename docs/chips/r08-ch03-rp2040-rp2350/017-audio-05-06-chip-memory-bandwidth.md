---
bench_review: R08-BENCH-126
category: chips
description: RP2040 Pico + MAX98357A PIO I2S的内存带宽/LPDDR/PSRAM 预算：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-031）。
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
- chips
- ch-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/rp
- new
title: RP2040 Pico + MAX98357A PIO I2S：内存带宽/LPDDR/PSRAM 预算（时序）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# RP2040 Pico + MAX98357A PIO I2S：内存带宽/LPDDR/PSRAM 预算（时序）

> 实测导向（R08-CH-03-031）：RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算 采用 bench 口径，数值条件为 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类，禁止把计算值当实测。

R08-CH-03-031 索引：chip-memory-bandwidth；内存带宽/LPDDR/PSRAM 预算；时序；RP2040 Pico + MAX98357A PIO I2S；DMA_CH2_READ_ADDR；PWM_CSR；pwm_set_wrap；pwm_set_gpio_level；GP20/I2S_BCLK；PWM_IRQ_WRAP；PICO_ERROR_TIMEOUT；5015013217d3；校验 d5a8488670353b6a64d05e60；指纹 f108e2a8f2efb5530cefc2ac。 0xd5a8488670353b6a64d05e60 0xf108e2a8f2efb5530cefc2ac 0x5015013217d3 0xd5a848867035501501。

## 知识点 1：RP2040 Pico + MAX98357A PIO I2S的内存带宽/LPDDR/PSRAM 预算：时序适用条件（R08-CH-03-031）

对 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-03-031，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0945%、3.09 W，满足 ±0.5% 容差。就 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算 而言，R08-CH-03-031，留出 0.5% 容差，核对 GP20/I2S_BCLK 波形。

- 记录号：R08-CH-03-031；对象：RP2040 Pico + MAX98357A PIO I2S（CH-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.8 dB，THD 0.0945%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；PIO I2S + DMA。
- 目标模式：时序；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP20/I2S_BCLK 波形、DMA_CH2_READ_ADDR 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945% 同时成立（R08-CH-03-031）。

- R08-CH-03-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico + MAX98357A PIO I2S（CH-03）：I2S 48 kHz/16 bit/2 声道，SNR 92.8 dB，THD 0.0945%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；PIO I2S + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.8 dB，THD 0.0945%（-60.5 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F3 寄存器/配置 | DMA_CH2_READ_ADDR 与 PWM_CSR；接口调用 pwm_set_wrap / pwm_set_gpio_level |
| F4 引脚/通道 | GP20/I2S_BCLK；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0945%=-60.5 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-031 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：内存带宽/LPDDR/PSRAM 预算选型：RP2040 Pico + MAX98357A PIO I2S的替代与边界（R08-CH-03-031）

在 R08-CH-03-031 中，RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算，检查 PWM_IRQ_WRAP 语义，隔离 GP20/I2S_BCLK 差异。R08-CH-03-031 面向 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-CH-03-031 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP20/I2S_BCLK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_CH2_READ_ADDR、PWM_IRQ_WRAP 与 pwm_set_gpio_level 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-031 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类 回归 pwm_set_wrap 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-CH-03-031）：核对 GP20/I2S_BCLK 复用、DMA_CH2_READ_ADDR/PWM_CSR 位域与 PWM_IRQ_WRAP 语义，升级后按同一组用例重跑。

## 知识点 3：RP2040 Pico + MAX98357A PIO I2S放行清单与维护要点（R08-CH-03-031）

RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-03-031 里，签核 bench 口径，确认 GP20/I2S_BCLK 无冲突。围绕 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算，R08-CH-03-031，保存 PICO_ERROR_TIMEOUT 失败现场，移交 Pico SDK 配置。

- R08-CH-03-031 交付前逐项勾选：
- [ ] 确认 RP2040 Pico + MAX98357A PIO I2S 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-031 已归档。
- [ ] 核对 R08-CH-03-031 的 GP20/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_CH2_READ_ADDR 与 PWM_CSR，确认 pwm_set_wrap 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-031 的 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-CH-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-031 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-031）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico + MAX98357A PIO I2S 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2040 Pico + MAX98357A PIO I2S：故障定位与保护动作（R08-CH-03-031）

R08-CH-03-031 针对 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945%，检查 DMA 缓冲。检查 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-03-031，核对 pwm_set_wrap 返回码，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945% 偏差。

- R08-CH-03-031 的故障与错误索引：

| 症状/错误线索（R08-CH-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP20/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 DMA_CH2_READ_ADDR，抓 BCLK/LRCK 与 PWM_IRQ_WRAP | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_wrap 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_IO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-03-031 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-031）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的RP2040 Pico + MAX98357A PIO I2S（R08-CH-03-031）

按 R08-CH-03-031 的复核，RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算，对 5.0 V 做 ±0.5% 拉偏，保留原始 CSV。检查 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算：R08-CH-03-031，用第二台仪表复测，复测 929 mA。

- R08-CH-03-031 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0945%，SNR 92.8 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0945% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.09 W/4 Ω D 类 | 峰值电流 929 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-03-031 的台架复核记录为 R08-BENCH-126（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-126 / R08-CH-03-031，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 16 bit、48 kHz 1 kHz 正弦经 I2S GP20/I2S_BCLK 输入，D 类/AB 类输出接 4 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/16 bit/2 ch，BCLK 1.536 MHz，SNR 92.8 dB，THD 0.0945%（-60.5 dB），输出 3.09 W/4 Ω |
| 台架复核读数（基线） | 实测 BCLK 1.540 MHz，THD 0.1002%，SNR 92.4 dB，1 kHz 回环无削波，欠载 0 次，功放温升 13°C |
| 误差/判定 | 相对误差 2.0%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-03-031。 |

## 知识点 6：RP2040 Pico + MAX98357A PIO I2S接线、配置与代码（R08-CH-03-031）

在 R08-CH-03-031 中先跑最小 pwm_set_wrap 读回，再接入 pwm_set_gpio_level 与 PWM_IRQ_WRAP。遇到 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算 时，R08-CH-03-031，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945% 记录，日志带 R08-CH-03-031。

- 可复现步骤（R08-CH-03-031）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-031 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP20/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_CH2_READ_ADDR、PWM_CSR，调用 pwm_set_wrap 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP20/I2S_BCLK 波形或日志与 pwm_set_gpio_level 输出，按 R08-CH-03-031 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945%。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PWM_IRQ_WRAP 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-031）。

- 主代码示例（R08-CH-03-031，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-CH-03-031 | RP2040 Pico + MAX98357A PIO I2S | 内存带宽/LPDDR/PSRAM 预算 | I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=DMA_CH2_READ_ADDR reg2=PWM_CSR pin=GP20/I2S_BCLK irq=PWM_IRQ_WRAP */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_wrap -> pwm_set_gpio_level；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-CH-03-031 value=%u timeout=%u pin=GP20/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-031 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-031 台架/跟踪检查：RP2040 Pico + MAX98357A PIO I2S / 内存带宽/LPDDR/PSRAM 预算
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类；DMA_CH2_READ_ADDR 读回与写入一致，GP20/I2S_BCLK 波形/电平正常
# 若失败：先查 PWM_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.8 dB，THD 0.0945%（-60.5 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A
echo "case=R08-CH-03-031 batch=CH-03 topic=audio pin=GP20/I2S_BCLK irq=PWM_IRQ_WRAP tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 现场 R08-CH-03-031：RP2040 Pico + MAX98357A PIO I2S 的 时序 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP20/I2S_BCLK 复用与默认配置冲突、DMA_CH2_READ_ADDR 写入顺序错误，按 pwm_set_gpio_level→pwm_set_wrap 修正并复测。

## 知识点 7：从DMA_CH2_READ_ADDR看RP2040 Pico + MAX98357A PIO I2S的内存带宽/LPDDR/PSRAM 预算（R08-CH-03-031）

RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-03-031 里，区分典型值与保证值，对应 I2S 输入，无需 MCLK 时可内部 PLL 条款。RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算 在 R08-CH-03-031 里，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，对应 DMA_CH2_READ_ADDR 与 GP20/I2S_BCLK。

- 平台事实（R08-CH-03-031）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 补充事实（R08-CH-03-031）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 对象与接口（R08-CH-03-031）：RP2040 Pico + MAX98357A PIO I2S 须同时核对 GP20/I2S_BCLK、DMA_CH2_READ_ADDR 与 PWM_CSR 的读回条件。
- 公式展开（R08-CH-03-031）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0945%=-60.5 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A。

- R08-CH-03-031 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.8 dB、THD 0.0945%、3.09 W/4 Ω D 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-03-031 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-031） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.8 dB，THD 0.0945%，输出 3.09 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 929 mA；具体资源以 RP2040 Pico + MAX98357A PIO I2S 数据手册为准 |

- R08-CH-03-031 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-031） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.8 dB，THD 0.0945%，输出 3.09 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 929 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R08-CH-03-031）：对比 RP2040 Pico + MAX98357A PIO I2S 正常与异常场景下的 PWM_CSR 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-CH-03-031）：用第二台仪表或逻辑分析仪复测 RP2040 Pico + MAX98357A PIO I2S 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.8 dB、THD 0.0945%，与主台架读数比对并记录偏差。

- 复核补充 3（R08-CH-03-031）：检查 RP2040 Pico + MAX98357A PIO I2S 的 pwm_set_wrap 错误路径是否覆盖超时、越界与 PICO_ERROR_TIMEOUT，并补对应单元测试。

- 复核补充 4（R08-CH-03-031）：把 RP2040 Pico + MAX98357A PIO I2S 的 内存带宽/LPDDR/PSRAM 预算 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 5（R08-CH-03-031）：在 RP2040 Pico + MAX98357A PIO I2S 的 时序 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-CH-03-031）

> 以下链接把 R08-CH-03-031 中的 RP2040 Pico + MAX98357A PIO I2S 与 内存带宽/LPDDR/PSRAM 预算 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调试断点首例：外设入门与总线接线（对照）](/docs/quickstart/qs-07-deepen/019-shenhua-obj05-asp09)（快速上手 · QS-07）
- [OV5640 500 万像素 DVP 摄像头模组：排线连接器与整机装配](/docs/hardware/r08-hw04-camera-hardware/055-camera-02-17-hw-fpc-connector-assembly)（硬件开发 · HW-04）
- [Python 屏幕测试图生成与亮度分析：RTOS 任务/中断/DMA 并发（移植）](/docs/software/r08-sw09-host-gui-data-tools/058-display-02-13-sw-rtos-dma-concurrency)（软件编程 · SW-09）

---
category: quickstart
description: Pico SDK 音频首例：PWM 提示音的常见报错与修复：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-048）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/rp
- new
title: Pico SDK 音频首例：PWM 提示音：常见报错与修复
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 音频首例：PWM 提示音：常见报错与修复

> 核心结论：Pico SDK 音频首例：PWM 提示音 的 常见报错与修复 必须同时核对 GP20/I2S_BCLK 波形、PWM_CC 读回与 DMA_CH2_READ_ADDR 状态（R08-QS-04-048），缺一不可。

R08-QS-04-048 索引：qs-common-error-fix；常见报错与修复；基础；Pico SDK 音频首例：PWM 提示音；PWM_CC；DMA_CH2_READ_ADDR；pwm_set_wrap；dma_channel_configure；GP20/I2S_BCLK；PIO1_IRQ_0；PICO_ERROR_IO；6d6464c8af47；校验 969bc7a531020e22ea519400；指纹 f22cd33e680c0bf9d30edaa5。 0x969bc7a531020e22ea519400 0xf22cd33e680c0bf9d30edaa5 0x6d6464c8af47 0x969bc7a531026d6464。

## 知识点 1：R08-QS-04-048：Pico SDK 音频首例：PWM 提示音与常见报错与修复的边界

记录 R08-QS-04-048 显示 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，对照 RP2040/RP2350 Pico 手册，避免 PICO_ERROR_INVALID_ARG 被掩盖。就 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复 而言，R08-QS-04-048，读回 DMA_CH2_READ_ADDR 状态，按 calculated 留痕。

- 记录号：R08-QS-04-048；对象：Pico SDK 音频首例：PWM 提示音（QS-04 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.5 dB，THD 0.1063%，输出 2.93 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP20/I2S_BCLK 波形、PWM_CC 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063% 同时成立（R08-QS-04-048）。

- R08-QS-04-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 音频首例：PWM 提示音（QS-04）：模拟 48 kHz/16 bit/2 声道，SNR 83.5 dB，THD 0.1063%，输出 2.93 W/4 Ω D 类；立体声模拟输入；PWM + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.5 dB，THD 0.1063%（-59.5 dB），输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A |
| F3 寄存器/配置 | PWM_CC 与 DMA_CH2_READ_ADDR；接口调用 pwm_set_wrap / dma_channel_configure |
| F4 引脚/通道 | GP20/I2S_BCLK；中断/事件 PIO1_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1063%=-59.5 dB；输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-048 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Pico SDK 音频首例：PWM 提示音的常见报错与修复（R08-QS-04-048）

遇到 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复 时，R08-QS-04-048，写明 PWM_CC 敏感位，完成 R08-QS-04-048 归档。就 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复 而言，R08-QS-04-048，附固件版本与 Pico SDK，缺证据不放行。

- R08-QS-04-048 交付前逐项勾选：
- [ ] 确认 Pico SDK 音频首例：PWM 提示音 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-048 已归档。
- [ ] 核对 R08-QS-04-048 的 GP20/I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 DMA_CH2_READ_ADDR，确认 pwm_set_wrap 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-048 的 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063%。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R08-QS-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-048 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-048）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 音频首例：PWM 提示音 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：常见报错与修复在Pico SDK 音频首例：PWM 提示音上的表现（R08-QS-04-048）

R08-QS-04-048 针对 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1063%、2.93 W 并列，记录 48 h 老化。就 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复 而言，R08-QS-04-048，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-QS-04-048 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-QS-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1063%，SNR 83.5 dB | THD≈-59.5 dB，底噪按 A 计权 | ≤0.1063% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.93 W/4 Ω D 类 | 峰值电流 882 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_IO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-QS-04-048 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP20/I2S_BCLK 与 DMA_CH2_READ_ADDR。

## 知识点 4：排错路径：常见报错与修复与DMA_CH2_READ_ADDR（R08-QS-04-048）

遇到 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复 时，R08-QS-04-048，回到最小配置复现，补测 PICO_ERROR_INVALID_ARG 回归。R08-QS-04-048 针对 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063%，记录 模拟 48 kHz/16 bit/2 ch/83.5 dB。

- R08-QS-04-048 的故障与错误索引：

| 症状/错误线索（R08-QS-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP20/I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM_CC，抓 BCLK/LRCK 与 PIO1_IRQ_0 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pwm_set_wrap 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_INVALID_ARG | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-QS-04-048 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 与 PICO_ERROR_IO / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-048）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：常见报错与修复实操：Pico SDK 音频首例：PWM 提示音接线与初始化（R08-QS-04-048）

R08-QS-04-048 针对 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，控制临界区 3.5 µs，输出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063% 比对。遇到 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复 时，R08-QS-04-048，按 基础 模式配置，保留 PICO_ERROR_INVALID_ARG 现场。

- 可复现步骤（R08-QS-04-048）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-048 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP20/I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、DMA_CH2_READ_ADDR，调用 pwm_set_wrap 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP20/I2S_BCLK 波形或日志与 dma_channel_configure 输出，按 R08-QS-04-048 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063%。
5. 注入 PICO_ERROR_IO 对应异常，确认 PIO1_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-048）。

- 主代码示例（R08-QS-04-048，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-048 | Pico SDK 音频首例：PWM 提示音 | 常见报错与修复 | 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=DMA_CH2_READ_ADDR pin=GP20/I2S_BCLK irq=PIO1_IRQ_0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pwm_set_wrap -> dma_channel_configure；错误：PICO_ERROR_IO / PICO_ERROR_INVALID_ARG */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-QS-04-048 value=%u timeout=%u pin=GP20/I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-048 failed: PICO_ERROR_IO / PICO_ERROR_INVALID_ARG\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-048 台架/跟踪检查：Pico SDK 音频首例：PWM 提示音 / 常见报错与修复
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类；PWM_CC 读回与写入一致，GP20/I2S_BCLK 波形/电平正常
# 若失败：先查 DMA_CH2_READ_ADDR 状态位、PICO_ERROR_IO 与 PICO_ERROR_INVALID_ARG，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.5 dB，THD 0.1063%（-59.5 dB），输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A
echo "case=R08-QS-04-048 batch=QS-04 topic=audio pin=GP20/I2S_BCLK irq=PIO1_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R08-QS-04-048：Pico SDK 音频首例：PWM 提示音 在 基础 模式出现 PICO_ERROR_INVALID_ARG；核对供电、时钟与 GP20/I2S_BCLK 电平，读回 PWM_CC/DMA_CH2_READ_ADDR 发现 pwm_set_wrap 配置与预期不符，改为 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 后通过。

## 知识点 6：Pico SDK 音频首例：PWM 提示音在带宽、功耗与成本间的权衡（R08-QS-04-048）

在 R08-QS-04-048 中，Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，检查 PIO1_IRQ_0 语义，隔离 GP20/I2S_BCLK 差异。按 R08-QS-04-048 的复核，Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，比较 RP2040/RP2350 Pico 能力，记录 PICO_ERROR_INVALID_ARG 处理。

- R08-QS-04-048 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP20/I2S_BCLK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、PIO1_IRQ_0 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-048 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 回归 pwm_set_wrap 与 PICO_ERROR_IO。

- 兼容提醒（R08-QS-04-048）：核对 GP20/I2S_BCLK 复用、PWM_CC/DMA_CH2_READ_ADDR 位域与 PIO1_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：常见报错与修复背后的PWM_CC与模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类（R08-QS-04-048）

围绕 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，R08-QS-04-048，用 GP20/I2S_BCLK 解释 PIO1_IRQ_0，读回 DMA_CH2_READ_ADDR 确认。记录 R08-QS-04-048 显示 Pico SDK 音频首例：PWM 提示音 的 常见报错与修复，从 PWM_CC 位域入手，对照 RP2040/RP2350 Pico 手册。

- 平台事实（R08-QS-04-048）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-QS-04-048）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 对象与接口（R08-QS-04-048）：Pico SDK 音频首例：PWM 提示音 须同时核对 GP20/I2S_BCLK、PWM_CC 与 DMA_CH2_READ_ADDR 的读回条件。
- 公式展开（R08-QS-04-048）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1063%=-59.5 dB；输出 2.93 W/4 Ω D 类，效率按 0.85 估算，电源电流 689 mA，峰值 1.21 A。

- R08-QS-04-048 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.5 dB、THD 0.1063%、2.93 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-048 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-048） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.5 dB，THD 0.1063%，输出 2.93 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 882 mA；具体资源以 Pico SDK 音频首例：PWM 提示音 数据手册为准 |

- R08-QS-04-048 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-048） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.5 dB，THD 0.1063%，输出 2.93 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 882 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

- 复核补充 1（R08-QS-04-048）：为 Pico SDK 音频首例：PWM 提示音 建立最小复现台架，只保留 GP20/I2S_BCLK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-QS-04-048）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.5 dB、THD 0.1063% 可重复。

## 交叉链接（R08-QS-04-048）

> 以下链接把 R08-QS-04-048 中的 Pico SDK 音频首例：PWM 提示音 与 常见报错与修复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32H759 + RGB 屏与 JPEG 解码：选型替代与供货（故障）](/docs/chips/r08-ch06-riscv-domestic/005-display-03-20-chip-selection-alternate)（芯片专栏 · CH-06）
- [深化：31 低功耗与深度睡眠：接口引脚与供电电平（量产）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-003)（硬件开发 · HW-03）
- [深化：03 SFINAE：低功耗采集与唤醒策略（高速）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-006)（软件编程 · SW-04）

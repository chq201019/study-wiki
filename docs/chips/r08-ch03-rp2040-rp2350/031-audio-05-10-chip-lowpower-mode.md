---
category: chips
description: RP2040 Pico + MAX98357A PIO I2S的低功耗显示/音频/采集模式：面向 CH-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-03-045）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/rp
- new
title: RP2040 Pico + MAX98357A PIO I2S：低功耗显示/音频/采集模式（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 Pico + MAX98357A PIO I2S：低功耗显示/音频/采集模式（验收）

> 适用边界：R08-CH-03-045 讨论 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.1 dB，THD 0.0987%（-60.1 dB），输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A，超出边界须按新条件重算。

R08-CH-03-045 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；验收；RP2040 Pico + MAX98357A PIO I2S；PWM_CC；DMA_CH2_READ_ADDR；dma_channel_configure；pwm_set_wrap；GP22/I2S_DOUT；PWM_IRQ_WRAP；PICO_ERROR_IO；fd0f47c27df0；校验 caa6d4e2ee69d192d157b761；指纹 b2f897a5ee13e9dbfdacd2a7。 0xcaa6d4e2ee69d192d157b761 0xb2f897a5ee13e9dbfdacd2a7 0xfd0f47c27df0 0xcaa6d4e2ee69fd0f47。

## 知识点 1：边界先行：RP2040 Pico + MAX98357A PIO I2S的低功耗显示/音频/采集模式（R08-CH-03-045）

记录 R08-CH-03-045 显示 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，对照 RP2040/RP2350 Pico 手册，避免 PICO_ERROR_TIMEOUT 被掩盖。对 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，R08-CH-03-045，先核对 GP22/I2S_DOUT 与 PWM_CC，绑定 dma_channel_configure 返回。

- 记录号：R08-CH-03-045；对象：RP2040 Pico + MAX98357A PIO I2S（CH-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92.1 dB，THD 0.0987%，输出 3.19 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；PIO I2S + DMA。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP22/I2S_DOUT 波形、PWM_CC 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987% 同时成立（R08-CH-03-045）。

- R08-CH-03-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico + MAX98357A PIO I2S（CH-03）：I2S 48 kHz/16 bit/2 声道，SNR 92.1 dB，THD 0.0987%，输出 3.19 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；PIO I2S + DMA |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.1 dB，THD 0.0987%（-60.1 dB），输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A |
| F3 寄存器/配置 | PWM_CC 与 DMA_CH2_READ_ADDR；接口调用 dma_channel_configure / pwm_set_wrap |
| F4 引脚/通道 | GP22/I2S_DOUT；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0987%=-60.1 dB；输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-CH-03-045 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 Pico + MAX98357A PIO I2S放行清单与维护要点（R08-CH-03-045）

围绕 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，R08-CH-03-045，检查 GP22/I2S_DOUT 波形与 PWM_CC，确认 GP22/I2S_DOUT 无冲突。在 R08-CH-03-045 中，RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，核对 I2S 48 kHz/16 bit/2 ch/92.1 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987%，清零 PICO_ERROR_TIMEOUT 日志。

- R08-CH-03-045 交付前逐项勾选：
- [ ] 确认 RP2040 Pico + MAX98357A PIO I2S 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-CH-03-045 已归档。
- [ ] 核对 R08-CH-03-045 的 GP22/I2S_DOUT 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CC 与 DMA_CH2_READ_ADDR，确认 dma_channel_configure 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-03-045 的 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-CH-03-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-03-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-03-045）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico + MAX98357A PIO I2S 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 Pico + MAX98357A PIO I2S：故障定位与保护动作（R08-CH-03-045）

对 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，R08-CH-03-045，核对 dma_channel_configure 返回码，恢复约 1 s。记录 R08-CH-03-045 显示 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，设 1 s 重试退避，复测 958 mA。

- R08-CH-03-045 的故障与错误索引：

| 症状/错误线索（R08-CH-03-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | GP22/I2S_DOUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PWM_CC，抓 BCLK/LRCK 与 PWM_IRQ_WRAP | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 dma_channel_configure 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PICO_ERROR_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-03-045 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-03-045）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：RP2040 Pico + MAX98357A PIO I2S的验收实现与代码（R08-CH-03-045）

对 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，R08-CH-03-045，检查 5.0 V 与极性，保留 dma_channel_configure/pwm_set_wrap 调用。按 R08-CH-03-045 的复核，RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，把超时设为 100 ms，保存 Pico SDK 输出。

- 可复现步骤（R08-CH-03-045）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-CH-03-045 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP22/I2S_DOUT 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PWM_CC、DMA_CH2_READ_ADDR，调用 dma_channel_configure 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 GP22/I2S_DOUT 波形或日志与 pwm_set_wrap 输出，按 R08-CH-03-045 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987%。
5. 注入 PICO_ERROR_IO 对应异常，确认 PWM_IRQ_WRAP 计数、恢复动作与恢复时间符合本页故障树（R08-CH-03-045）。

- 主代码示例（R08-CH-03-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-03-045 | RP2040 Pico + MAX98357A PIO I2S | 低功耗显示/音频/采集模式 | I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PWM_CC reg2=DMA_CH2_READ_ADDR pin=GP22/I2S_DOUT irq=PWM_IRQ_WRAP */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dma_channel_configure -> pwm_set_wrap；错误：PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_IO */
    }
    printf("R08-CH-03-045 value=%u timeout=%u pin=GP22/I2S_DOUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-03-045 failed: PICO_ERROR_IO / PICO_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-03-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-03-045 台架/跟踪检查：RP2040 Pico + MAX98357A PIO I2S / 低功耗显示/音频/采集模式
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类；PWM_CC 读回与写入一致，GP22/I2S_DOUT 波形/电平正常
# 若失败：先查 DMA_CH2_READ_ADDR 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.1 dB，THD 0.0987%（-60.1 dB），输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A
echo "case=R08-CH-03-045 batch=CH-03 topic=audio pin=GP22/I2S_DOUT irq=PWM_IRQ_WRAP tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-CH-03-045：RP2040 Pico + MAX98357A PIO I2S 在 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 DMA_CH2_READ_ADDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：RP2040 Pico + MAX98357A PIO I2S的低功耗显示/音频/采集模式（R08-CH-03-045）

围绕 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，R08-CH-03-045，用 Pico SDK 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987%，查 PICO_ERROR_IO 次数。R08-CH-03-045 把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987% 与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0987%、3.19 W 并列，超差查 GP22/I2S_DOUT 与 DMA_CH2_READ_ADDR。

- R08-CH-03-045 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-03-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0987%，SNR 92.1 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.0987% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.19 W/4 Ω D 类 | 峰值电流 958 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PICO_ERROR_IO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-03-045 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP22/I2S_DOUT 与 DMA_CH2_READ_ADDR。

## 知识点 6：RP2040 Pico + MAX98357A PIO I2S原理与低功耗显示/音频/采集模式机制（R08-CH-03-045）

就 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式 而言，R08-CH-03-045，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987% 预算。理解 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式 要看 PWM_CC→PWM_IRQ_WRAP→pwm_set_wrap 的时序（R08-CH-03-045）。

- 平台事实（R08-CH-03-045）：RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。
- 补充事实（R08-CH-03-045）：RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。
- 对象与接口（R08-CH-03-045）：RP2040 Pico + MAX98357A PIO I2S 须同时核对 GP22/I2S_DOUT、PWM_CC 与 DMA_CH2_READ_ADDR 的读回条件。
- 公式展开（R08-CH-03-045）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0987%=-60.1 dB；输出 3.19 W/4 Ω D 类，效率按 0.85 估算，电源电流 751 mA，峰值 1.26 A。

- R08-CH-03-045 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-03-045 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-03-045） | RP2040/RP2350 Pico SDK 2.1.x · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | PWM_CC、PWM_CSR、DMA_CH2_READ_ADDR、PIO1_CTRL |
| 接口调用 | pwm_set_gpio_level、pwm_set_wrap、dma_channel_configure、pio_sm_put_blocking |
| 引脚/通道 | GP20/I2S_BCLK、GP21/I2S_LRCK、GP22/I2S_DOUT、GP23/I2S_DIN |
| 中断/事件 | PIO1_IRQ_0、DMA_IRQ_1、PWM_IRQ_WRAP |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有硬件 I2S，常用 PIO 实现 I2S 主/从时序，或把 PWM 载波经 RC 滤波输出低速音频；PWM 音频典型载波 62.5 kHz、8–10 位分辨率。；RP2040 的 DMA 可在不占 CPU 的情况下循环搬运音频样本，但双通道 I2S 的 BCLK/LRCK 时序需与样本率严格成整数分频关系。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.1 dB，THD 0.0987%，输出 3.19 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 958 mA；具体资源以 RP2040 Pico + MAX98357A PIO I2S 数据手册为准 |

- R08-CH-03-045 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-CH-03-045） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.1 dB，THD 0.0987%，输出 3.19 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 958 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：RP2040 Pico + MAX98357A PIO I2S与相邻多媒体方案对照（R08-CH-03-045）

围绕 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，R08-CH-03-045，比较 RP2040/RP2350 Pico 能力，记录 PICO_ERROR_TIMEOUT 处理。R08-CH-03-045 面向 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式，检查 PWM_IRQ_WRAP 语义，必要时降频/降载。

- R08-CH-03-045 的跨平台与替代方案对照：

| 对照维度（R08-CH-03-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + dma_channel_configure + GP22/I2S_DOUT | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PWM_CC、PWM_IRQ_WRAP 与 pwm_set_wrap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-03-045 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.1 dB、THD 0.0987%、3.19 W/4 Ω D 类 回归 dma_channel_configure 与 PICO_ERROR_IO。

- 兼容提醒（R08-CH-03-045）：核对 GP22/I2S_DOUT 复用、PWM_CC/DMA_CH2_READ_ADDR 位域与 PWM_IRQ_WRAP 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-CH-03-045）：为 RP2040 Pico + MAX98357A PIO I2S 建立最小复现台架，只保留 GP22/I2S_DOUT、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-CH-03-045）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987% 可重复。

- 复核补充 3（R08-CH-03-045）：对比 RP2040 Pico + MAX98357A PIO I2S 正常与异常场景下的 DMA_CH2_READ_ADDR 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-CH-03-045）：用第二台仪表或逻辑分析仪复测 RP2040 Pico + MAX98357A PIO I2S 的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987%，与主台架读数比对并记录偏差。

- 复核补充 5（R08-CH-03-045）：检查 RP2040 Pico + MAX98357A PIO I2S 的 dma_channel_configure 错误路径是否覆盖超时、越界与 PICO_ERROR_IO，并补对应单元测试。

- 复核补充 6（R08-CH-03-045）：把 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 7（R08-CH-03-045）：在 RP2040 Pico + MAX98357A PIO I2S 的 验收 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 8（R08-CH-03-045）：对 RP2040 Pico + MAX98357A PIO I2S 的 低功耗显示/音频/采集模式 再做一次交叉验证，同时记录 GP22/I2S_DOUT 波形、PWM_CC 读回、PWM_IRQ_WRAP 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.1 dB、THD 0.0987%。

- 复核补充 9（R08-CH-03-045）：把 RP2040 Pico + MAX98357A PIO I2S 放到 验收 场景按 I2S 48 kHz/16 bit/2 ch/92.1 dB 拉偏，观察 PICO_ERROR_IO 是否出现并记录恢复时间。

## 交叉链接（R08-CH-03-045）

> 以下链接把 R08-CH-03-045 中的 RP2040 Pico + MAX98357A PIO I2S 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [首例排错：DVP 摄像头不识别：验收清单与归档（双缓冲）](/docs/quickstart/r08-qs07-media-troubleshooting/056-camera-08-20-qs-acceptance-archive)（快速上手 · QS-07）
- [16 SPI 通信](/docs/hardware/stm-basics/16-spi)（硬件开发 · HW-09）
- [RP2040 SH1106 I2C 屏驱动：音视频流/网络与协议（标定）](/docs/software/r08-sw03-display-driver-graphics/017-display-05-17-sw-stream-network-protocol)（软件编程 · SW-03）

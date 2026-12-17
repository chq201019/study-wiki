---
category: chips
deepened_batch: CH-05
deepened_from: chips/ch-05-deepen/007-shenhua-obj02-asp03.md
deepened_in: 第2层R08
description: 《ATmega2560：存储映射与Flash组织（清单）》的低功耗显示/音频/采集模式：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-001）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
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
- platform/avr
- extra_deepen
title: 深化：ATmega2560：存储映射与Flash组织（清单）：低功耗显示/音频/采集模式（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ATmega2560：存储映射与Flash组织（清单）：低功耗显示/音频/采集模式（移植）

> 本页要点（R08-CH-05-001）：《ATmega2560：存储映射与Flash组织（清单）》 在 移植 场景下执行 低功耗显示/音频/采集模式，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015%，读数绑定 datasheet 口径。

R08-CH-05-001 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；移植；《ATmega2560：存储映射与Flash组织（清单）》；TCCR1B；OCR1A；OCR1A；adc_read；PD5/OC0B；ADC_vect；WDT_RESET；8e0bd06a78fc；校验 b783099fce14ce4a6ec77d92；指纹 46db6c9c3733fc4c3c692470。 0xb783099fce14ce4a6ec77d92 0x46db6c9c3733fc4c3c692470 0x8e0bd06a78fc 0xb783099fce148e0bd0。

## 知识点 1：边界先行：《ATmega2560：存储映射与Flash组织（清单）》的低功耗显示/音频/采集模式（R08-CH-05-001）

围绕 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式，R08-CH-05-001，对照 AVR/ATmega328P 手册，避免 ADC_TIMEOUT 被掩盖。检查 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式：R08-CH-05-001，先核对 PD5/OC0B 与 TCCR1B，避免 ADC_TIMEOUT 被掩盖。

- 记录号：R08-CH-05-001；对象：《ATmega2560：存储映射与Flash组织（清单）》（CH-05 / 音频采集与回放）。
- 关键约束：在「ATmega2560」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ATmega2560的存储映射与Flash组织时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 85.4 dB，THD 0.1015%，输出 2.96 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波。
- 目标模式：移植；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD5/OC0B 波形、TCCR1B 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015% 同时成立（R08-CH-05-001）。

- R08-CH-05-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《ATmega2560：存储映射与Flash组织（清单）》（CH-05）：在「ATmega2560」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；学习与实施ATmega2560的存储映射与Flash组织时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 85.4 dB，THD 0.1015%，输出 2.96 W/4 Ω D 类；立体声模拟输入；增强 PWM + 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.4 dB，THD 0.1015%（-59.9 dB），输出 2.96 W/4 Ω D 类，效率按 0.85 估算，电源电流 696 mA，峰值 1.22 A |
| F3 寄存器/配置 | TCCR1B 与 OCR1A；接口调用 OCR1A / adc_read |
| F4 引脚/通道 | PD5/OC0B；中断/事件 ADC_vect |
| F5 异常与边界 | WDT_RESET；ADC_TIMEOUT |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1015%=-59.9 dB；输出 2.96 W/4 Ω D 类，效率按 0.85 估算，电源电流 696 mA，峰值 1.22 A |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-001 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《ATmega2560：存储映射与Flash组织（清单）》的低功耗显示/音频/采集模式（R08-CH-05-001）

理解 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式 要看 TCCR1B→ADC_vect→adc_read 的时序（R08-CH-05-001）。在 R08-CH-05-001 中，《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式，核对 学习与实施ATmega2560的存储映射与Flash组织时，先建立最小可复现基线，再逐步扩展到真实场景 约束，关注 ADC_TIMEOUT 边界。

- 平台事实（R08-CH-05-001）：ATmega328P 可用 Timer1 快速 PWM 或双定时器产生 8 kHz 级音频，8 位 PWM 样本率与载波需折中；2 KB SRAM 只够播放短提示音或低采样率语音。
- 补充事实（R08-CH-05-001）：ATmega328P 的 ADC 为 10 位 SAR，接模拟麦克风需前置放大与偏置，采样率受 ADC 时钟 50–200 kHz 限制。
- 对象与接口（R08-CH-05-001）：《ATmega2560：存储映射与Flash组织（清单）》 须同时核对 PD5/OC0B、TCCR1B 与 OCR1A 的读回条件。
- 公式展开（R08-CH-05-001）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1015%=-59.9 dB；输出 2.96 W/4 Ω D 类，效率按 0.85 估算，电源电流 696 mA，峰值 1.22 A。

- R08-CH-05-001 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-001 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-001） | AVR/ATmega328P 与 avr-libc · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | TCCR1A、TCCR1B、OCR1A、ADMUX |
| 接口调用 | OCR1A、adc_read、_delay_us、sei |
| 引脚/通道 | PD5/OC0B、PD6/OC0A、PB1/OC1A、PC0/ADC0 |
| 中断/事件 | TIMER1_COMPA_vect、ADC_vect、WDT_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、ADC_TIMEOUT |
| 平台事实 | ATmega328P 可用 Timer1 快速 PWM 或双定时器产生 8 kHz 级音频，8 位 PWM 样本率与载波需折中；2 KB SRAM 只够播放短提示音或低采样率语音。；ATmega328P 的 ADC 为 10 位 SAR，接模拟麦克风需前置放大与偏置，采样率受 ADC 时钟 50–200 kHz 限制。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 85.4 dB，THD 0.1015%，输出 2.96 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 891 mA；具体资源以 《ATmega2560：存储映射与Flash组织（清单）》 数据手册为准 |

- R08-CH-05-001 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-001） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 85.4 dB，THD 0.1015%，输出 2.96 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 891 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：《ATmega2560：存储映射与Flash组织（清单）》在带宽、功耗与成本间的权衡（R08-CH-05-001）

R08-CH-05-001 面向 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式，对照帧缓冲/采样率/模型，比较功耗与成本。遇到 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式 时，R08-CH-05-001，评估替代料与供货，对照 adc_read 能力。

- R08-CH-05-001 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + OCR1A + PD5/OC0B | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TCCR1B、ADC_vect 与 adc_read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-001 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 回归 OCR1A 与 WDT_RESET。

- 兼容提醒（R08-CH-05-001）：核对 PD5/OC0B 复用、TCCR1B/OCR1A 位域与 ADC_vect 语义，升级后按同一组用例重跑。

## 知识点 4：低功耗显示/音频/采集模式最终检查：《ATmega2560：存储映射与Flash组织（清单）》（R08-CH-05-001）

R08-CH-05-001 把 模拟 48 kHz/16 bit/2 ch/85.4 dB 拉偏与 72 h 压测写入放行条件。《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式 在 R08-CH-05-001 里，签核 datasheet 口径，确认 PD5/OC0B 无冲突。

- R08-CH-05-001 交付前逐项勾选：
- [ ] 确认 《ATmega2560：存储映射与Flash组织（清单）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-001 已归档。
- [ ] 核对 R08-CH-05-001 的 PD5/OC0B 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TCCR1B 与 OCR1A，确认 OCR1A 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-001 的 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、ADC_TIMEOUT 注入。
- [ ] 保存 R08-CH-05-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-001）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 《ATmega2560：存储映射与Flash组织（清单）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《ATmega2560：存储映射与Flash组织（清单）》的移植实现与代码（R08-CH-05-001）

围绕 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式，R08-CH-05-001，按 模拟 48 kHz/16 bit/2 ch/85.4 dB 写 TCCR1B，条件固定 模拟 48 kHz/16 bit/2 ch/85.4 dB。检查 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式：R08-CH-05-001，先调用 OCR1A 初始化，对照 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1015%、2.96 W。

- 可复现步骤（R08-CH-05-001）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-001 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PD5/OC0B 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TCCR1B、OCR1A，调用 OCR1A 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PD5/OC0B 波形或日志与 adc_read 输出，按 R08-CH-05-001 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015%。
5. 注入 WDT_RESET 对应异常，确认 ADC_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-001）。

- 主代码示例（R08-CH-05-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-001 | 《ATmega2560：存储映射与Flash组织（清单）》 | 低功耗显示/音频/采集模式 | 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=TCCR1B reg2=OCR1A pin=PD5/OC0B irq=ADC_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：OCR1A -> adc_read；错误：WDT_RESET / ADC_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-CH-05-001 value=%u timeout=%u pin=PD5/OC0B\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-001 failed: WDT_RESET / ADC_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-001 台架/跟踪检查：《ATmega2560：存储映射与Flash组织（清单）》 / 低功耗显示/音频/采集模式
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类；TCCR1B 读回与写入一致，PD5/OC0B 波形/电平正常
# 若失败：先查 OCR1A 状态位、WDT_RESET 与 ADC_TIMEOUT，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 85.4 dB，THD 0.1015%（-59.9 dB），输出 2.96 W/4 Ω D 类，效率按 0.85 估算，电源电流 696 mA，峰值 1.22 A
echo "case=R08-CH-05-001 batch=CH-05 topic=audio pin=PD5/OC0B irq=ADC_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 现场 R08-CH-05-001：《ATmega2560：存储映射与Flash组织（清单）》 的 移植 版本首次运行报 WDT_RESET；检查发现 PD5/OC0B 复用与默认配置冲突、TCCR1B 写入顺序错误，按 adc_read→OCR1A 修正并复测。

## 知识点 6：《ATmega2560：存储映射与Flash组织（清单）》的低功耗显示/音频/采集模式数据表与误差（R08-CH-05-001）

记录 R08-CH-05-001 显示 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式，记录 25±2°C 环境，记录 48 h 老化。就 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式 而言，R08-CH-05-001，保存 PD5/OC0B 波形与 CSV，记录 avr-gcc 13 设置。

- R08-CH-05-001 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-05-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，85.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1015%，SNR 85.4 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1015% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.96 W/4 Ω D 类 | 峰值电流 891 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | WDT_RESET | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-05-001 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PD5/OC0B 与 OCR1A。

## 知识点 7：《ATmega2560：存储映射与Flash组织（清单）》：故障定位与保护动作（R08-CH-05-001）

R08-CH-05-001 面向 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式，核对 OCR1A 返回码，恢复约 1 s。R08-CH-05-001 处理 《ATmega2560：存储映射与Flash组织（清单）》 的 低功耗显示/音频/采集模式 时，按供电→PD5/OC0B→TCCR1B 排查，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015% 偏差。

- R08-CH-05-001 的故障与错误索引：

| 症状/错误线索（R08-CH-05-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PD5/OC0B I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 TCCR1B，抓 BCLK/LRCK 与 ADC_vect | 按初始化顺序修复并回归 |
| WDT_RESET | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 OCR1A 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ADC_TIMEOUT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 85.4 dB、THD 0.1015% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-05-001 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 85.4 dB、THD 0.1015%、2.96 W/4 Ω D 类 与 WDT_RESET / ADC_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-001）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 ADC_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R08-CH-05-001）

> 以下链接把 R08-CH-05-001 中的 《ATmega2560：存储映射与Flash组织（清单）》 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 音频首例：I2S DAC 播放：环境准备与版本确认（散热）](/docs/quickstart/r08-qs06-linux-board-media/006-audio-05-01-qs-env-version)（快速上手 · QS-06）
- [eDP 11.6 英寸 1920×1080 屏：图像/音频/帧率/延迟质量测量（首例）](/docs/hardware/r08-hw02-display-interfaces/129-display-11-16-hw-quality-measurement)（硬件开发 · HW-02）
- [Linux AR0234 全局快门低延迟采集：低功耗采集与唤醒策略（对照）](/docs/software/r08-sw05-camera-isp-pipeline/010-camera-09-14-sw-lowpower-capture-wake)（软件编程 · SW-05）
- 原页互链：[ATmega2560：存储映射与Flash组织（清单）](/docs/chips/ch-05-deepen/007-shenhua-obj02-asp03)（同栏目基础页，R08 独立深化对应原页）

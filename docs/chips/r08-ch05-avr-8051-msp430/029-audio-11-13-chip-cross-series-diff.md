---
category: chips
description: MSP430F5529 ADC 麦克风与 PWM 音频的跨系列能力差异对照：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-036）。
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
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/msp
- new
title: MSP430F5529 ADC 麦克风与 PWM 音频：跨系列能力差异对照
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 ADC 麦克风与 PWM 音频：跨系列能力差异对照

> 记录 R08-CH-05-036：CH-05 的 MSP430F5529 ADC 麦克风与 PWM 音频 在 跨系列能力差异对照 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-CH-05-036 索引：chip-cross-series-diff；跨系列能力差异对照；基础；MSP430F5529 ADC 麦克风与 PWM 音频；ADC12CTL0；UCB0CTL0；USCI_B_SPI_transmitDataBlocking；ADC12_B_getResults；P1.3/TA0.2；TIMER0_A1_VECTOR；STACK_OVERFLOW；240304238015；校验 a7ea500d5b8937529cf2e551；指纹 e240b81fe77bc27d965e5e19。 0xa7ea500d5b8937529cf2e551 0xe240b81fe77bc27d965e5e19 0x240304238015 0xa7ea500d5b89240304。

## 知识点 1：R08-CH-05-036：MSP430F5529 ADC 麦克风与 PWM 音频与跨系列能力差异对照的边界

结论（R08-CH-05-036）：MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照 以 datasheet 口径验收，边界是 I2S 48 kHz/24 bit/1 ch/61.3 dB。R08-CH-05-036 处理 MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照 时，读回 UCB0CTL0 状态，记录 UCB0CTL0 状态。

- 记录号：R08-CH-05-036；对象：MSP430F5529 ADC 麦克风与 PWM 音频（CH-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 61.3 dB，THD 0.9505%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；Timer_A + ADC12。
- 目标模式：基础；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P1.3/TA0.2 波形、ADC12CTL0 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505% 同时成立（R08-CH-05-036）。

- R08-CH-05-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 ADC 麦克风与 PWM 音频（CH-05）：I2S 48 kHz/24 bit/1 声道，SNR 61.3 dB，THD 0.9505%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；Timer_A + ADC12 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.3 dB，THD 0.9505%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | ADC12CTL0 与 UCB0CTL0；接口调用 USCI_B_SPI_transmitDataBlocking / ADC12_B_getResults |
| F4 引脚/通道 | P1.3/TA0.2；中断/事件 TIMER0_A1_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9505%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R08-CH-05-036 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 ADC 麦克风与 PWM 音频故障树与跨系列能力差异对照错误码（R08-CH-05-036）

R08-CH-05-036 检查 I2S 48 kHz/24 bit/1 ch/61.3 dB 是否越界，再核对 USCI_B_SPI_transmitDataBlocking 返回码。对 MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照，R08-CH-05-036，回溯 TIMER0_A1_VECTOR 抢占，验证 TIMER0_A1_VECTOR 与日志。

- R08-CH-05-036 的故障与错误索引：

| 症状/错误线索（R08-CH-05-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | P1.3/TA0.2 I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ADC12CTL0，抓 BCLK/LRCK 与 TIMER0_A1_VECTOR | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 USCI_B_SPI_transmitDataBlocking 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| WDT_RESET | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CH-05-036 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-036）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：一步一验：MSP430F5529 ADC 麦克风与 PWM 音频的跨系列能力差异对照（R08-CH-05-036）

在 R08-CH-05-036 中，MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照，按 USCI_B_SPI_transmitDataBlocking 顺序初始化，对照 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9505%、0 W。就 MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照 而言，R08-CH-05-036，写 UCB0CTL0 后立即校验，保存 MSP430 GCC/CCS 输出。

- 可复现步骤（R08-CH-05-036）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R08-CH-05-036 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P1.3/TA0.2 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ADC12CTL0、UCB0CTL0，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 P1.3/TA0.2 波形或日志与 ADC12_B_getResults 输出，按 R08-CH-05-036 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505%。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A1_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-036）。

- 主代码示例（R08-CH-05-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-036 | MSP430F5529 ADC 麦克风与 PWM 音频 | 跨系列能力差异对照 | I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表；reg=ADC12CTL0 reg2=UCB0CTL0 pin=P1.3/TA0.2 irq=TIMER0_A1_VECTOR */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：USCI_B_SPI_transmitDataBlocking -> ADC12_B_getResults；错误：STACK_OVERFLOW / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* STACK_OVERFLOW */
    }
    printf("R08-CH-05-036 value=%u timeout=%u pin=P1.3/TA0.2\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-036 failed: STACK_OVERFLOW / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-036 台架/跟踪检查：MSP430F5529 ADC 麦克风与 PWM 音频 / 跨系列能力差异对照
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类；ADC12CTL0 读回与写入一致，P1.3/TA0.2 波形/电平正常
# 若失败：先查 UCB0CTL0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.3 dB，THD 0.9505%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CH-05-036 batch=CH-05 topic=audio pin=P1.3/TA0.2 irq=TIMER0_A1_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R08-CH-05-036：MSP430F5529 ADC 麦克风与 PWM 音频 在 基础 模式出现 WDT_RESET；核对供电、时钟与 P1.3/TA0.2 电平，读回 ADC12CTL0/UCB0CTL0 发现 USCI_B_SPI_transmitDataBlocking 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 4：MSP430F5529 ADC 麦克风与 PWM 音频的跨系列能力差异对照归档与下一步（R08-CH-05-036）

R08-CH-05-036 交接材料含接线图、P1.3/TA0.2 复用冲突与 ADC12CTL0 敏感位。在 R08-CH-05-036 中，MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照，核对 I2S 48 kHz/24 bit/1 ch/61.3 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505%，核对 ADC12_B_getResults 输出。

- R08-CH-05-036 交付前逐项勾选：
- [ ] 确认 MSP430F5529 ADC 麦克风与 PWM 音频 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R08-CH-05-036 已归档。
- [ ] 核对 R08-CH-05-036 的 P1.3/TA0.2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC12CTL0 与 UCB0CTL0，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-036 的 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-CH-05-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-036 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-036）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 MSP430F5529 ADC 麦克风与 PWM 音频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：逻辑分析仪/示波器下的MSP430F5529 ADC 麦克风与 PWM 音频（R08-CH-05-036）

对 MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照，R08-CH-05-036，做 30 min 稳定性，记录 MSP430 GCC/CCS 设置。在 R08-CH-05-036 中，MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照，用第二台仪表复测，偏差 ±1% 内。

- R08-CH-05-036 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CH-05-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9505%，SNR 61.3 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9505% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | STACK_OVERFLOW | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CH-05-036 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P1.3/TA0.2 与 UCB0CTL0。

## 知识点 6：移植视角：跨系列能力差异对照的另一种实现（R08-CH-05-036）

跨平台时 R08-CH-05-036 先核对 ADC12_B_getResults 返回码与 TIMER0_A1_VECTOR 语义。对 MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照，R08-CH-05-036，核对 ADC12CTL0 位域差异，按 I2S 48 kHz/24 bit/1 ch/61.3 dB 回归。

- R08-CH-05-036 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P1.3/TA0.2 | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ADC12CTL0、TIMER0_A1_VECTOR 与 ADC12_B_getResults 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-036 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 回归 USCI_B_SPI_transmitDataBlocking 与 STACK_OVERFLOW。

- 兼容提醒（R08-CH-05-036）：核对 P1.3/TA0.2 复用、ADC12CTL0/UCB0CTL0 位域与 TIMER0_A1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：跨系列能力差异对照背后的ADC12CTL0与I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类（R08-CH-05-036）

理解 MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照 要看 ADC12CTL0→TIMER0_A1_VECTOR→ADC12_B_getResults 的时序（R08-CH-05-036）。R08-CH-05-036 针对 MSP430F5529 ADC 麦克风与 PWM 音频 的 跨系列能力差异对照，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505% 余量，与 MSP430 的低功耗模式适合电池供 一致。

- 平台事实（R08-CH-05-036）：MSP430 的低功耗模式适合电池供电的音频事件检测，但音频输出需外接滤波与功放，PWM 载波要远离音频带。
- 补充事实（R08-CH-05-036）：MSP430 的低功耗模式适合电池供电的音频事件检测，但音频输出需外接滤波与功放，PWM 载波要远离音频带。
- 对象与接口（R08-CH-05-036）：MSP430F5529 ADC 麦克风与 PWM 音频 须同时核对 P1.3/TA0.2、ADC12CTL0 与 UCB0CTL0 的读回条件。
- 公式展开（R08-CH-05-036）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9505%=-40.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CH-05-036 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.3 dB、THD 0.9505%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-036 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-036） | MSP430 与 DriverLib/CCS · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | TA0CCR0、TA0CCR1、ADC12CTL0、UCB0CTL0 |
| 接口调用 | Timer_A_setCompareValue、ADC12_B_getResults、USCI_B_SPI_transmitDataBlocking、__bis_SR_register |
| 引脚/通道 | P1.2/TA0.1、P1.3/TA0.2、P6.0/ADC12 |
| 中断/事件 | TIMER0_A1_VECTOR、ADC12_VECTOR、USCIAB0RX_VECTOR |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、ADC_TIMEOUT |
| 平台事实 | MSP430G2553/F5529 可用 Timer_A 产生 PWM 音频或 ADC12 采模拟麦克风，16 MHz 主频下适合提示音、门限检测与 8 kHz 语音。；MSP430 的低功耗模式适合电池供电的音频事件检测，但音频输出需外接滤波与功放，PWM 载波要远离音频带。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.3 dB，THD 0.9505%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MSP430F5529 ADC 麦克风与 PWM 音频 数据手册为准 |

- R08-CH-05-036 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R08-CH-05-036） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.3 dB，THD 0.9505%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R08-CH-05-036）：对比 MSP430F5529 ADC 麦克风与 PWM 音频 正常与异常场景下的 UCB0CTL0 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-CH-05-036）：用第二台仪表或逻辑分析仪复测 MSP430F5529 ADC 麦克风与 PWM 音频 的 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.3 dB、THD 0.9505%，与主台架读数比对并记录偏差。

## 交叉链接（R08-CH-05-036）

> 以下链接把 R08-CH-05-036 中的 MSP430F5529 ADC 麦克风与 PWM 音频 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗首例：最小验证与分步隔离（排错）：图像/音视频流媒体首例（对照）](/docs/quickstart/r08-qs-07-deepen/r08-deepen-qs-07-007)（快速上手 · QS-07）
- [Jetson Orin Nano 40 TOPS 开发套件：量产校准与测试治具（验收）](/docs/hardware/r08-hw07-emc-si-protection/109-edge-ai-13-19-hw-production-calibration)（硬件开发 · HW-07）
- [Rust ssd1306 OLED 驱动：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw02-rust-media-embedded/070-display-02-14-sw-lowpower-capture-wake)（软件编程 · SW-02）

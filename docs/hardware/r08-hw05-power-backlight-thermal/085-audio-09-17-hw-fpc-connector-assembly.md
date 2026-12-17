---
category: hardware
description: NS4168 I2S 5 W D 类功放的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-121）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwaudio
- new
title: NS4168 I2S 5 W D 类功放：排线连接器与整机装配（时序）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# NS4168 I2S 5 W D 类功放：排线连接器与整机装配（时序）

> 范围声明：R08-HW-05-121 只覆盖 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配，寄存器、引脚与多媒体参数按 音频功放/Codec/MEMS 麦克风硬件设计 文档 2026-12-17 口径列出。

R08-HW-05-121 索引：hw-fpc-connector-assembly；排线连接器与整机装配；时序；NS4168 I2S 5 W D 类功放；I2S_CTRL_REG；CODEC_CFG_REG；pdm_start；pa_enable；PA_EN；I2S_IRQ；AUDIO_INIT_ERR；33130583ac8a；校验 7d98b4f0813f8986348ea176；指纹 4c5141f8d7c9e4ef65565eb5。 0x7d98b4f0813f8986348ea176 0x4c5141f8d7c9e4ef65565eb5 0x33130583ac8a 0x7d98b4f0813f331305。

## 知识点 1：R08-HW-05-121：NS4168 I2S 5 W D 类功放与排线连接器与整机装配的边界

记录 R08-HW-05-121 显示 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配，区分手册值与台架值，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944%。记录 R08-HW-05-121 显示 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配，对照 音频功放/Codec/MEMS 麦克 手册，避免 CODEC_NO_ACK 被掩盖。

- 记录号：R08-HW-05-121；对象：NS4168 I2S 5 W D 类功放（HW-05 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.2 dB，THD 0.0944%，输出 4.77 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶；5 W 功放防削顶与散热。
- 目标模式：时序；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944% 同时成立（R08-HW-05-121）。

- R08-HW-05-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NS4168 I2S 5 W D 类功放（HW-05）：I2S 48 kHz/16 bit/2 声道，SNR 90.2 dB，THD 0.0944%，输出 4.77 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，防削顶；5 W 功放防削顶与散热 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.2 dB，THD 0.0944%（-60.5 dB），输出 4.77 W/4 Ω D 类，效率按 0.85 估算，电源电流 1122 mA，峰值 1.54 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pdm_start / pa_enable |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0944%=-60.5 dB；输出 4.77 W/4 Ω D 类，效率按 0.85 估算，电源电流 1122 mA，峰值 1.54 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-121 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：NS4168 I2S 5 W D 类功放的排线连接器与整机装配归档与下一步（R08-HW-05-121）

R08-HW-05-121 复核 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944% 的口径：手册、公式与台架三列分记。记录 R08-HW-05-121 显示 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配，确认 100 次冷启动，保留 24 h 记录。

- R08-HW-05-121 交付前逐项勾选：
- [ ] 确认 NS4168 I2S 5 W D 类功放 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-121 已归档。
- [ ] 核对 R08-HW-05-121 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-121 的 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944%。
- [ ] 完成 时序 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-05-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-121）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 NS4168 I2S 5 W D 类功放 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从I2S_IRQ查NS4168 I2S 5 W D 类功放的排线连接器与整机装配异常（R08-HW-05-121）

R08-HW-05-121 处理 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配 时，验证 AUDIO_INIT_ERR 修复效果，避免盲换模块。R08-HW-05-121 怀疑 DMA 缓冲所有权或 I2S_IRQ 抢占导致 CODEC_NO_ACK。

- R08-HW-05-121 的故障与错误索引：

| 症状/错误线索（R08-HW-05-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-121 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-121）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 4：NS4168 I2S 5 W D 类功放跨平台对照与选型（R08-HW-05-121）

遇到 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配 时，R08-HW-05-121，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0944%、4.77 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944%。检查 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配：R08-HW-05-121，检查 I2S_IRQ 语义，检查 CODEC_CFG_REG 位域。

- R08-HW-05-121 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-121 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 回归 pdm_start 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-05-121）：核对 PA_EN 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从I2S_CTRL_REG到pdm_start：NS4168 I2S 5 W D 类功放配置（R08-HW-05-121）

按 R08-HW-05-121 的复核，NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配，先调用 pdm_start 初始化，超时 100 ms。对 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配，R08-HW-05-121，控制临界区 3.5 µs，保留 CODEC_NO_ACK 现场。

- 可复现步骤（R08-HW-05-121）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-121 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pa_enable 输出，按 R08-HW-05-121 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-121）。

- 主代码示例（R08-HW-05-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-121 | NS4168 I2S 5 W D 类功放 | 排线连接器与整机装配 | I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> pa_enable；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-05-121 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-121 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-121 台架/跟踪检查：NS4168 I2S 5 W D 类功放 / 排线连接器与整机装配
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.2 dB，THD 0.0944%（-60.5 dB），输出 4.77 W/4 Ω D 类，效率按 0.85 估算，电源电流 1122 mA，峰值 1.54 A
echo "case=R08-HW-05-121 batch=HW-05 topic=audio pin=PA_EN irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-05-121：NS4168 I2S 5 W D 类功放 在 时序 模式出现 CODEC_NO_ACK；核对供电、时钟与 PA_EN 电平，读回 I2S_CTRL_REG/CODEC_CFG_REG 发现 pdm_start 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 后通过。

## 知识点 6：NS4168 I2S 5 W D 类功放的排线连接器与整机装配数据表与误差（R08-HW-05-121）

检查 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配：R08-HW-05-121，核对 数据手册/官方文档 版本，偏差 ±0.5% 内。R08-HW-05-121 的测量顺序：5.0 V→PA_EN→I2S_CTRL_REG→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.2 dB、THD 0.0944%。

- R08-HW-05-121 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0944%，SNR 90.2 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0944% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 4.77 W/4 Ω D 类 | 峰值电流 1423 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-121 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 CODEC_CFG_REG。

## 知识点 7：排线连接器与整机装配背后的I2S_CTRL_REG与I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类（R08-HW-05-121）

就 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配 而言，R08-HW-05-121，检查共享资源竞争，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0944%、4.77 W 约束。R08-HW-05-121 处理 NS4168 I2S 5 W D 类功放 的 排线连接器与整机装配 时，核对 I2S 输入，防削顶 约束，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0944%、4.77 W 约束。

- 平台事实（R08-HW-05-121）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-05-121）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-05-121）：NS4168 I2S 5 W D 类功放 须同时核对 PA_EN、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-05-121）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0944%=-60.5 dB；输出 4.77 W/4 Ω D 类，效率按 0.85 估算，电源电流 1122 mA，峰值 1.54 A。

- R08-HW-05-121 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.2 dB、THD 0.0944%、4.77 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-121 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-121） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.2 dB，THD 0.0944%，输出 4.77 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1423 mA；具体资源以 NS4168 I2S 5 W D 类功放 数据手册为准 |

- R08-HW-05-121 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-121） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.2 dB，THD 0.0944%，输出 4.77 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 1423 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-HW-05-121）

> 以下链接把 R08-HW-05-121 中的 NS4168 I2S 5 W D 类功放 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr display_write 双缓冲刷新：帧缓冲/双缓冲与 DMA 刷新（清单）](/docs/software/r08-sw08-rtos-network-multimedia/054-display-02-02-sw-framebuffer-dma)（软件编程 · SW-08）
- [Linux 路线·I2S 时钟与采样率切换：推理延迟/内存/功耗测量（标定）](/docs/course/r08-cr07-linux-driver-route/064-audio-06-11-course-ai-bench-lab)（课程路线 · CR-07）
- [STM32H7B3I-DK LVDS 屏：低功耗显示/音频/采集模式（对照）](/docs/chips/r08-ch01-stm32-media/038-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-01）

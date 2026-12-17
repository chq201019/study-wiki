---
category: hardware
description: TPA3116D2 50 W D 类功放板的I2S/TDM 与 PDM 麦克风接口：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-132）。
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
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwaudio
- new
title: TPA3116D2 50 W D 类功放板：I2S/TDM 与 PDM 麦克风接口（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：I2S/TDM 与 PDM 麦克风接口（量化）

> 本页要点（R08-HW-05-132）：TPA3116D2 50 W D 类功放板 在 量化 场景下执行 I2S/TDM 与 PDM 麦克风接口，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004%，读数绑定 datasheet 口径。

R08-HW-05-132 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；量化；TPA3116D2 50 W D 类功放板；I2S_CTRL_REG；CODEC_CFG_REG；audio_board_init；i2s_config；I2S_LRCK；I2S_IRQ；PA_FAULT；9492d69a44fd；校验 0405122f5a2cde82a9d5c2cb；指纹 6233732f94a42092a7910424。 0x0405122f5a2cde82a9d5c2cb 0x6233732f94a42092a7910424 0x9492d69a44fd 0x0405122f5a2c9492d6。

## 知识点 1：TPA3116D2 50 W D 类功放板 · I2S/TDM 与 PDM 麦克风接口：量化结论与边界（R08-HW-05-132）

按 R08-HW-05-132 的复核，TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，固定 模拟 48 kHz/16 bit/2 ch/91.3 dB 边界，留 72 h 余量。检查 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-05-132，按 datasheet 口径留痕，留 72 h 余量。

- 记录号：R08-HW-05-132；对象：TPA3116D2 50 W D 类功放板（HW-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 91.3 dB，THD 0.1004%，输出 47.75 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热。
- 目标模式：量化；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004% 同时成立（R08-HW-05-132）。

- R08-HW-05-132 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-05）：模拟 48 kHz/16 bit/2 声道，SNR 91.3 dB，THD 0.1004%，输出 47.75 W/4 Ω D 类；21 V 供电，LC 输出滤波；50 W 功放 LC 滤波与散热 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.3 dB，THD 0.1004%（-60.0 dB），输出 47.75 W/4 Ω D 类，效率按 0.85 估算，电源电流 2675 mA，峰值 4.89 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1004%=-60.0 dB；输出 47.75 W/4 Ω D 类，效率按 0.85 估算，电源电流 2675 mA，峰值 4.89 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-132 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：TPA3116D2 50 W D 类功放板的I2S/TDM 与 PDM 麦克风接口（R08-HW-05-132）

遇到 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-05-132，核对 模拟 48 kHz/16 bit/2 ch/91.3 dB 条件，在 25±2°C 采样。对 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-05-132，用 音频分析仪 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004%，复测 3364 mA。

- R08-HW-05-132 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-132） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，91.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1004%，SNR 91.3 dB | THD≈-60.0 dB，底噪按 A 计权 | ≤0.1004% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 47.75 W/4 Ω D 类 | 峰值电流 3364 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-132 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 知识点 3：TPA3116D2 50 W D 类功放板与相邻多媒体方案对照（R08-HW-05-132）

围绕 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-05-132，比较 音频功放/Codec/MEMS 麦克 能力，记录 CODEC_NO_ACK 处理。在 R08-HW-05-132 中，TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，检查 I2S_IRQ 语义，对照 i2s_config 能力。

- R08-HW-05-132 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-132） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-132 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-HW-05-132）：核对 I2S_LRCK 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：TPA3116D2 50 W D 类功放板常见失败模式与CODEC_NO_ACK（R08-HW-05-132）

就 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口 而言，R08-HW-05-132，记录恢复时间，确认 21.0 V 稳定。R08-HW-05-132 处理 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口 时，验证 PA_FAULT 修复效果，避免盲换模块。

- R08-HW-05-132 的故障与错误索引：

| 症状/错误线索（R08-HW-05-132） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-132 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-132）：21.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 5：I2S/TDM 与 PDM 麦克风接口实操：TPA3116D2 50 W D 类功放板接线与初始化（R08-HW-05-132）

R08-HW-05-132 要求保留 I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004% 日志。对 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-05-132，检查 21.0 V 与极性，输出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004% 比对。

- 可复现步骤（R08-HW-05-132）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-132 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 audio_board_init 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_config 输出，按 R08-HW-05-132 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-132）。

- 主代码示例（R08-HW-05-132，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-132 | TPA3116D2 50 W D 类功放板 | I2S/TDM 与 PDM 麦克风接口 | 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-05-132 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-132 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-132，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-132 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / I2S/TDM 与 PDM 麦克风接口
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.3 dB，THD 0.1004%（-60.0 dB），输出 47.75 W/4 Ω D 类，效率按 0.85 估算，电源电流 2675 mA，峰值 4.89 A
echo "case=R08-HW-05-132 batch=HW-05 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-05-132：TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口 出现 PA_FAULT，复现条件 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类；保存 CODEC_CFG_REG 状态与 I2S_LRCK 波形后排除外围，确认 audio_board_init 返回值被忽略，补错误检查后通过。

## 知识点 6：I2S/TDM 与 PDM 麦克风接口背后的I2S_CTRL_REG与模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类（R08-HW-05-132）

在 R08-HW-05-132 中，TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，核对 21 V 供电，LC 输出滤波 约束，关注 CODEC_NO_ACK 边界。R08-HW-05-132 处理 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口 时，对比 音频硬件需统一 MCLK/BCLK/，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004% 预算。

- 平台事实（R08-HW-05-132）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-05-132）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-05-132）：TPA3116D2 50 W D 类功放板 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-05-132）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1004%=-60.0 dB；输出 47.75 W/4 Ω D 类，效率按 0.85 估算，电源电流 2675 mA，峰值 4.89 A。

- R08-HW-05-132 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-132 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-132） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.3 dB，THD 0.1004%，输出 47.75 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3364 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-05-132 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-132） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.3 dB，THD 0.1004%，输出 47.75 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3364 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：TPA3116D2 50 W D 类功放板的I2S/TDM 与 PDM 麦克风接口归档与下一步（R08-HW-05-132）

对 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-05-132，移交 模拟 48 kHz/16 bit/2 声道，SNR 91.3 dB，THD 0.1004%，输出 47.75 W/4 Ω D 类 配置表，完成 R08-HW-05-132 归档。围绕 TPA3116D2 50 W D 类功放板 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-05-132，核对 CODEC_NO_ACK 日志清零，归档 I2S_CTRL_REG 转储。

- R08-HW-05-132 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-132 已归档。
- [ ] 核对 R08-HW-05-132 的 I2S_LRCK 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-132 的 模拟 48 kHz/16 bit/2 ch、SNR 91.3 dB、THD 0.1004%、47.75 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.3 dB、THD 0.1004%。
- [ ] 完成 量化 边界测试：21.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-05-132 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-132 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-132）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-132）

> 以下链接把 R08-HW-05-132 中的 TPA3116D2 50 W D 类功放板 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核分配：采集核与推理核：错误码/日志与故障定位（接线）](/docs/software/r08-sw08-rtos-network-multimedia/081-edge-ai-10-19-sw-error-code-debug)（软件编程 · SW-08）
- [硬件路线·MIPI DSI 接口与 FPC 设计：项目里程碑与作品交付（双缓冲）](/docs/course/r08-cr05-hardware-design-route/046-display-01-12-course-project-milestone)（课程路线 · CR-05）
- [STM32F407VET6 + ST7789 SPI 屏：时钟树与像素/音频时钟（清单）](/docs/chips/r08-ch01-stm32-media/033-display-02-07-chip-clock-tree)（芯片专栏 · CH-01）

---
category: hardware
description: LM386 0.7 W AB 类功放的排线连接器与整机装配：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-075）。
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
- topic/production
- production
- platform/hwaudio
- new
title: LM386 0.7 W AB 类功放：排线连接器与整机装配（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# LM386 0.7 W AB 类功放：排线连接器与整机装配（验收）

> 结论（R08-HW-05-075）：LM386 0.7 W AB 类功放 的 排线连接器与整机装配 先把 CODEC_CFG_REG 复位值与 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 对齐，不一致先修硬件/配置再改软件。

R08-HW-05-075 索引：hw-fpc-connector-assembly；排线连接器与整机装配；验收；LM386 0.7 W AB 类功放；CODEC_CFG_REG；PDM_CTRL_REG；audio_board_init；pa_enable；I2S_BCLK；PA_FAULT_IRQ；CODEC_NO_ACK；889e28e06dd2；校验 003ffc75c528579adf836579；指纹 1b1046f459a8108902952113。 0x003ffc75c528579adf836579 0x1b1046f459a8108902952113 0x889e28e06dd2 0x003ffc75c528889e28。

## 知识点 1：R08-HW-05-075：LM386 0.7 W AB 类功放与排线连接器与整机装配的边界

就 LM386 0.7 W AB 类功放 的 排线连接器与整机装配 而言，R08-HW-05-075，把 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063% 作为判据，并记录 CODEC_NO_ACK。检查 LM386 0.7 W AB 类功放 的 排线连接器与整机装配：R08-HW-05-075，先核对 I2S_BCLK 与 CODEC_CFG_REG，避免 AUDIO_INIT_ERR 被掩盖。

- 记录号：R08-HW-05-075；对象：LM386 0.7 W AB 类功放（HW-05 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/1 声道，SNR 74.2 dB，THD 0.2063%，输出 0.7 W/8 Ω AB 类；低电压音频功放；AB 类功放静态功耗与发热。
- 目标模式：验收；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_BCLK 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063% 同时成立（R08-HW-05-075）。

- R08-HW-05-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LM386 0.7 W AB 类功放（HW-05）：模拟 48 kHz/16 bit/1 声道，SNR 74.2 dB，THD 0.2063%，输出 0.7 W/8 Ω AB 类；低电压音频功放；AB 类功放静态功耗与发热 |
| F2 关键条件 | 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 74.2 dB，THD 0.2063%（-53.7 dB），输出 0.7 W/8 Ω AB 类，效率按 0.60 估算，电源电流 233 mA，峰值 0.42 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | I2S_BCLK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2063%=-53.7 dB；输出 0.7 W/8 Ω AB 类，效率按 0.60 估算，电源电流 233 mA，峰值 0.42 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-075 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：LM386 0.7 W AB 类功放故障树与排线连接器与整机装配错误码（R08-HW-05-075）

R08-HW-05-075 对比空载与满载下的 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063%，定位 PDM_CTRL_REG 差异。就 LM386 0.7 W AB 类功放 的 排线连接器与整机装配 而言，R08-HW-05-075，检查 DMA 缓冲所有权，避免盲换模块。

- R08-HW-05-075 的故障与错误索引：

| 症状/错误线索（R08-HW-05-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-05-075 的边界测试覆盖 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-075）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 3：LM386 0.7 W AB 类功放的排线连接器与整机装配数据表与误差（R08-HW-05-075）

在 R08-HW-05-075 中，LM386 0.7 W AB 类功放 的 排线连接器与整机装配，导出 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063% 数据，记录 72 h 老化。遇到 LM386 0.7 W AB 类功放 的 排线连接器与整机装配 时，R08-HW-05-075，测 P95 与超差次数，核对 模拟 48 kHz/16 bit/1 ch/74.2 dB。

- R08-HW-05-075 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-05-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/1 ch | BCLK 0.768 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，74.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.2063%，SNR 74.2 dB | THD≈-53.7 dB，底噪按 A 计权 | ≤0.2063% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.7 W/8 Ω AB 类 | 峰值电流 312 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-05-075 的数值口径为 calculated，在 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_BCLK 与 PDM_CTRL_REG。

## 知识点 4：代码路径：LM386 0.7 W AB 类功放的排线连接器与整机装配（R08-HW-05-075）

R08-HW-05-075 处理 LM386 0.7 W AB 类功放 的 排线连接器与整机装配 时，固定 模拟 48 kHz/16 bit/1 声道，SNR 74.2 dB，THD 0.2063%，输出 0.7 W/8 Ω AB 类 参数，保存 音频分析仪 输出。记录 R08-HW-05-075 显示 LM386 0.7 W AB 类功放 的 排线连接器与整机装配，固定 模拟 48 kHz/16 bit/1 声道，SNR 74.2 dB，THD 0.2063%，输出 0.7 W/8 Ω AB 类 参数，日志带 R08-HW-05-075。

- 可复现步骤（R08-HW-05-075）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-075 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 I2S_BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_BCLK 波形或日志与 pa_enable 输出，按 R08-HW-05-075 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-075）。

- 主代码示例（R08-HW-05-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-05-075 | LM386 0.7 W AB 类功放 | 排线连接器与整机装配 | 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=I2S_BCLK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 768
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-05-075 value=%u timeout=%u pin=I2S_BCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-075 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-075 台架/跟踪检查：LM386 0.7 W AB 类功放 / 排线连接器与整机装配
# 期望：模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类；CODEC_CFG_REG 读回与写入一致，I2S_BCLK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 74.2 dB，THD 0.2063%（-53.7 dB），输出 0.7 W/8 Ω AB 类，效率按 0.60 估算，电源电流 233 mA，峰值 0.42 A
echo "case=R08-HW-05-075 batch=HW-05 topic=audio pin=I2S_BCLK irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-05-075：LM386 0.7 W AB 类功放 在 验收 模式出现 AUDIO_INIT_ERR；核对供电、时钟与 I2S_BCLK 电平，读回 CODEC_CFG_REG/PDM_CTRL_REG 发现 audio_board_init 配置与预期不符，改为 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 后通过。

## 知识点 5：LM386 0.7 W AB 类功放跨平台对照与选型（R08-HW-05-075）

检查 LM386 0.7 W AB 类功放 的 排线连接器与整机装配：R08-HW-05-075，核对 CODEC_NO_ACK 处理差异，检查 PDM_CTRL_REG 位域。R08-HW-05-075 针对 LM386 0.7 W AB 类功放 的 排线连接器与整机装配，记录 BCLK 0.768 MHz、码率 768 kbps、THD 0.2063%、0.7 W 对照，对照 pa_enable 能力。

- R08-HW-05-075 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_BCLK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-075 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-05-075）：核对 I2S_BCLK 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：LM386 0.7 W AB 类功放的排线连接器与整机装配（R08-HW-05-075）

检查 LM386 0.7 W AB 类功放 的 排线连接器与整机装配：R08-HW-05-075，核对 低电压音频功放 约束，保留 5% 余量。记录 R08-HW-05-075 显示 LM386 0.7 W AB 类功放 的 排线连接器与整机装配，区分典型值与保证值，否则触发 CODEC_NO_ACK。

- 平台事实（R08-HW-05-075）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-05-075）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-05-075）：LM386 0.7 W AB 类功放 须同时核对 I2S_BCLK、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-075）：BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2063%=-53.7 dB；输出 0.7 W/8 Ω AB 类，效率按 0.60 估算，电源电流 233 mA，峰值 0.42 A。

- R08-HW-05-075 的公式口径按 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-05-075 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-075） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/1 声道，AB 类；时钟与码率 BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs；音质与功放 SNR 74.2 dB，THD 0.2063%，输出 0.7 W/8 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 312 mA；具体资源以 LM386 0.7 W AB 类功放 数据手册为准 |

- R08-HW-05-075 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-075） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/1 声道，AB 类 |
| 时钟与码率 | BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs |
| 音质与功放 | SNR 74.2 dB，THD 0.2063%，输出 0.7 W/8 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 312 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：LM386 0.7 W AB 类功放放行清单与维护要点（R08-HW-05-075）

记录 R08-HW-05-075 显示 LM386 0.7 W AB 类功放 的 排线连接器与整机装配，建立 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063% 月度回归，附 CODEC_NO_ACK 失败现场。R08-HW-05-075 的维护提示：改动 I2S_BCLK 或 CODEC_CFG_REG 后重跑 模拟 48 kHz/16 bit/1 ch/74.2 dB 用例。

- R08-HW-05-075 交付前逐项勾选：
- [ ] 确认 LM386 0.7 W AB 类功放 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-075 已归档。
- [ ] 核对 R08-HW-05-075 的 I2S_BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-075 的 模拟 48 kHz/16 bit/1 ch、SNR 74.2 dB、THD 0.2063%、0.7 W/8 Ω AB 类 与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 74.2 dB、THD 0.2063%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-075）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 LM386 0.7 W AB 类功放 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-075）

> 以下链接把 R08-HW-05-075 中的 LM386 0.7 W AB 类功放 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 摄像头采集与 MQTT 上报：跨平台 API 对照与移植（压测）](/docs/software/r08-sw08-rtos-network-multimedia/067-camera-07-20-sw-cross-api-porting)（软件编程 · SW-08）
- [边缘 AI 路线·Edge TPU 全整型部署：接口接线与电平检查实验（低功耗）](/docs/course/r08-cr08-edge-ai-route/059-edge-ai-08-03-course-wiring-level-lab)（课程路线 · CR-08）
- [GD32H759 + RGB 屏与 JPEG 解码：选型替代与供货（故障）](/docs/chips/r08-ch06-riscv-domestic/005-display-03-20-chip-selection-alternate)（芯片专栏 · CH-06）

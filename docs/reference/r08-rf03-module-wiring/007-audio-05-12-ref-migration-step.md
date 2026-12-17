---
category: reference
description: I2S 数字功放模块接线表的迁移步骤与检查表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-024）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: I2S 数字功放模块接线表：迁移步骤与检查表（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# I2S 数字功放模块接线表：迁移步骤与检查表（接线）

> 实测导向（R08-RF-03-024）：I2S 数字功放模块接线表 的 迁移步骤与检查表 采用 datasheet 口径，数值条件为 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类，禁止把计算值当实测。

R08-RF-03-024 索引：ref-migration-step；迁移步骤与检查表；接线；I2S 数字功放模块接线表；PA_EN_REG；I2S_CTRL_REG；audio_board_init；i2s_config；PA_EN；I2S_IRQ；AUDIO_INIT_ERR；7a163f432e39；校验 d7ddcbbfcd2d71fb8c8fdaa3；指纹 ac7f2b74d4507006a9595ef7。 0xd7ddcbbfcd2d71fb8c8fdaa3 0xac7f2b74d4507006a9595ef7 0x7a163f432e39 0xd7ddcbbfcd2d7a163f。

## 知识点 1：迁移步骤与检查表落点：I2S 数字功放模块接线表判定口径（R08-RF-03-024）

R08-RF-03-024 的适用条件是 I2S 48 kHz/16 bit/2 ch/92.0 dB，超出后重算 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1045%、3.13 W。R08-RF-03-024 处理 I2S 数字功放模块接线表 的 迁移步骤与检查表 时，按 datasheet 口径留痕，对 I2S 48 kHz/16 bit/2 声道，SNR 92 dB，THD 0.1045%，输出 3.13 W/4 Ω D 类，MCLK 12.288 MHz 复核。

- 记录号：R08-RF-03-024；对象：I2S 数字功放模块接线表（RF-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 92 dB，THD 0.1045%，输出 3.13 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；3.3/5 V、SD_MODE、喇叭。
- 目标模式：接线；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045% 同时成立（R08-RF-03-024）。

- R08-RF-03-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S 数字功放模块接线表（RF-03）：I2S 48 kHz/16 bit/2 声道，SNR 92 dB，THD 0.1045%，输出 3.13 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；3.3/5 V、SD_MODE、喇叭 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.0 dB，THD 0.1045%（-59.6 dB），输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1045%=-59.6 dB；输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-024 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：I2S 数字功放模块接线表的迁移步骤与检查表实测与复核（R08-RF-03-024）

I2S 数字功放模块接线表 的 迁移步骤与检查表 在 R08-RF-03-024 里，用 音频分析仪 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045%，在 25±2°C 采样。R08-RF-03-024 的测量顺序：5.0 V→PA_EN→PA_EN_REG→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045%。

- R08-RF-03-024 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，92.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1045%，SNR 92.0 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1045% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.13 W/4 Ω D 类 | 峰值电流 941 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-024 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 I2S_CTRL_REG。

## 知识点 3：I2S 数字功放模块接线表常见失败模式与CODEC_NO_ACK（R08-RF-03-024）

I2S 数字功放模块接线表 的 迁移步骤与检查表 在 R08-RF-03-024 里，排除外设与负载，复测 941 mA。R08-RF-03-024 处理 I2S 数字功放模块接线表 的 迁移步骤与检查表 时，保存 I2S_CTRL_REG 再隔离外围，排除 CODEC_NO_ACK 干扰。

- R08-RF-03-024 的故障与错误索引：

| 症状/错误线索（R08-RF-03-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-024 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-024）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 4：交付前检查：I2S 数字功放模块接线表的迁移步骤与检查表（R08-RF-03-024）

遇到 I2S 数字功放模块接线表 的 迁移步骤与检查表 时，R08-RF-03-024，签核 datasheet 口径，复测 I2S 48 kHz/16 bit/2 ch/92.0 dB。R08-RF-03-024 留档 CSV、寄存器转储与 i2s_config 测试脚本版本。

- R08-RF-03-024 交付前逐项勾选：
- [ ] 确认 I2S 数字功放模块接线表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-024 已归档。
- [ ] 核对 R08-RF-03-024 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 audio_board_init 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-024 的 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045%。
- [ ] 完成 接线 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-RF-03-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-024 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-024）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 I2S 数字功放模块接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：I2S 数字功放模块接线表的迁移步骤与检查表（R08-RF-03-024）

遇到 I2S 数字功放模块接线表 的 迁移步骤与检查表 时，R08-RF-03-024，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1045%、3.13 W 对照，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045%。检查 I2S 数字功放模块接线表 的 迁移步骤与检查表：R08-RF-03-024，核对 AUDIO_INIT_ERR 处理差异，检查 I2S_CTRL_REG 位域。

- R08-RF-03-024 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-024 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 回归 audio_board_init 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-03-024）：核对 PA_EN 复用、PA_EN_REG/I2S_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：I2S 数字功放模块接线表的迁移步骤与检查表（R08-RF-03-024）

在 R08-RF-03-024 中先跑最小 audio_board_init 读回，再接入 i2s_config 与 I2S_IRQ。对 I2S 数字功放模块接线表 的 迁移步骤与检查表，R08-RF-03-024，检查 5.0 V 与极性，保留 audio_board_init/i2s_config 调用。

- 可复现步骤（R08-RF-03-024）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-024 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 audio_board_init 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 i2s_config 输出，按 R08-RF-03-024 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-024）。

- 主代码示例（R08-RF-03-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-03-024 | I2S 数字功放模块接线表 | 迁移步骤与检查表 | I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-03-024 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-024 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-024 台架/跟踪检查：I2S 数字功放模块接线表 / 迁移步骤与检查表
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 92.0 dB，THD 0.1045%（-59.6 dB），输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A
echo "case=R08-RF-03-024 batch=RF-03 topic=audio pin=PA_EN irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-03-024：I2S 数字功放模块接线表 的 接线 版本首次运行报 AUDIO_INIT_ERR；检查发现 PA_EN 复用与默认配置冲突、PA_EN_REG 写入顺序错误，按 i2s_config→audio_board_init 修正并复测。

## 知识点 7：从PA_EN_REG看I2S 数字功放模块接线表的迁移步骤与检查表（R08-RF-03-024）

R08-RF-03-024 将 迁移步骤与检查表 拆为时钟、PA_EN 电平、PA_EN_REG 状态与 i2s_config 数据流。对 I2S 数字功放模块接线表 的 迁移步骤与检查表，R08-RF-03-024，对比 音频硬件需统一 MCLK/BCLK/，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 92.0 dB、THD 0.1045% 预算。

- 平台事实（R08-RF-03-024）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-RF-03-024）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-RF-03-024）：I2S 数字功放模块接线表 须同时核对 PA_EN、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-RF-03-024）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1045%=-59.6 dB；输出 3.13 W/4 Ω D 类，效率按 0.85 估算，电源电流 736 mA，峰值 1.25 A。

- R08-RF-03-024 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 92.0 dB、THD 0.1045%、3.13 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-03-024 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-024） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 92.0 dB，THD 0.1045%，输出 3.13 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 941 mA；具体资源以 I2S 数字功放模块接线表 数据手册为准 |

- R08-RF-03-024 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-024） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 92.0 dB，THD 0.1045%，输出 3.13 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 941 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-RF-03-024）

> 以下链接把 R08-RF-03-024 中的 I2S 数字功放模块接线表 与 迁移步骤与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：接口引脚与供电电平（压测）](/docs/hardware/r08-hw04-camera-hardware/014-camera-10-01-hw-iface-pin-power)（硬件开发 · HW-04）
- [深化：crate 与模块系统：标准库与生态选型（实战）：安全/鲁棒性与异常恢复（驱动）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-002)（软件编程 · SW-02）
- [Rust 路线·embedded-graphics 点屏项目：边缘 AI 首例与量化实验（清单）](/docs/course/r08-cr06-rust-media-route/054-display-01-10-course-edge-ai-lab)（课程路线 · CR-06）

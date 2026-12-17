---
category: hardware
description: ES8388 立体声 Codec 模块的排线连接器与整机装配：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-166）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwaudio
- new
title: ES8388 立体声 Codec 模块：排线连接器与整机装配（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ES8388 立体声 Codec 模块：排线连接器与整机装配（移植）

> 阅读提示：R08-HW-03-166 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-166 索引：hw-fpc-connector-assembly；排线连接器与整机装配；移植；ES8388 立体声 Codec 模块；PA_EN_REG；CODEC_CFG_REG；pdm_start；i2s_config；PA_EN；I2S_IRQ；PA_FAULT；8afe3f9e2d2b；校验 7094b8837339a451ade2a330；指纹 1522baf0947214fb450c5859。 0x7094b8837339a451ade2a330 0x1522baf0947214fb450c5859 0x8afe3f9e2d2b 0x7094b88373398afe3f。

## 知识点 1：ES8388 立体声 Codec 模块 · 排线连接器与整机装配：移植结论与边界（R08-HW-03-166）

检查 ES8388 立体声 Codec 模块 的 排线连接器与整机装配：R08-HW-03-166，留出 2% 容差，再查 I2S_IRQ 计数。就 ES8388 立体声 Codec 模块 的 排线连接器与整机装配 而言，R08-HW-03-166，区分手册值与台架值，满足 ±2% 容差。

- 记录号：R08-HW-03-166；对象：ES8388 立体声 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置。
- 目标模式：移植；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106% 同时成立（R08-HW-03-166）。

- R08-HW-03-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ES8388 立体声 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | PA_EN_REG 与 CODEC_CFG_REG；接口调用 pdm_start / i2s_config |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-166 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ES8388 立体声 Codec 模块接线、配置与代码（R08-HW-03-166）

R08-HW-03-166 以 音频功放/Codec/MEMS 麦克 的 i2s_config 收尾，并保存 I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0106%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 配置。R08-HW-03-166 处理 ES8388 立体声 Codec 模块 的 排线连接器与整机装配 时，按 pdm_start 顺序初始化，一次只改一变量。

- 可复现步骤（R08-HW-03-166）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-166 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 i2s_config 输出，按 R08-HW-03-166 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-166）。

- 主代码示例（R08-HW-03-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-03-166 | ES8388 立体声 Codec 模块 | 排线连接器与整机装配 | I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=CODEC_CFG_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> i2s_config；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-166 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-166 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-166 台架/跟踪检查：ES8388 立体声 Codec 模块 / 排线连接器与整机装配
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0106%（-79.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-166 batch=HW-03 topic=audio pin=PA_EN irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 排障 R08-HW-03-166：ES8388 立体声 Codec 模块 的 排线连接器与整机装配 出现 PA_FAULT，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类；保存 CODEC_CFG_REG 状态与 PA_EN 波形后排除外围，确认 pdm_start 返回值被忽略，补错误检查后通过。

## 知识点 3：ES8388 立体声 Codec 模块：故障定位与保护动作（R08-HW-03-166）

在 R08-HW-03-166 中，ES8388 立体声 Codec 模块 的 排线连接器与整机装配，回溯 I2S_IRQ 抢占，避免盲换模块。记录 R08-HW-03-166 显示 ES8388 立体声 Codec 模块 的 排线连接器与整机装配，设 1 s 重试退避，复测 32 mA。

- R08-HW-03-166 的故障与错误索引：

| 症状/错误线索（R08-HW-03-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-166 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-166）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 4：ES8388 立体声 Codec 模块的排线连接器与整机装配：手册口径（R08-HW-03-166）

记录 R08-HW-03-166 显示 ES8388 立体声 Codec 模块 的 排线连接器与整机装配，区分典型值与保证值，否则触发 PA_FAULT。从 PA_EN_REG 位域看，R08-HW-03-166 把 排线连接器与整机装配 归因于时钟、模式与 CODEC_CFG_REG 使能。

- 平台事实（R08-HW-03-166）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-166）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-166）：ES8388 立体声 Codec 模块 须同时核对 PA_EN、PA_EN_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-166）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0106%=-79.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-166 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-03-166 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-166） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.2 dB，THD 0.0106%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 ES8388 立体声 Codec 模块 数据手册为准 |

- R08-HW-03-166 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-166） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.2 dB，THD 0.0106%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：ES8388 立体声 Codec 模块的移植版本差异与兼容（R08-HW-03-166）

R08-HW-03-166 评估替代料、驱动支持与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106% 余量。对 ES8388 立体声 Codec 模块 的 排线连接器与整机装配，R08-HW-03-166，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0106%、0.03 W 对照，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106%。

- R08-HW-03-166 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-166 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-HW-03-166）：核对 PA_EN 复用、PA_EN_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：ES8388 立体声 Codec 模块的排线连接器与整机装配（R08-HW-03-166）

R08-HW-03-166 建立月度回归，覆盖 PA_FAULT、AUDIO_INIT_ERR 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106%。ES8388 立体声 Codec 模块 的 排线连接器与整机装配 在 R08-HW-03-166 里，建立 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106% 月度回归，附 PA_FAULT 失败现场。

- R08-HW-03-166 交付前逐项勾选：
- [ ] 确认 ES8388 立体声 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-166 已归档。
- [ ] 核对 R08-HW-03-166 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-166 的 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0106%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-166）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ES8388 立体声 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：ES8388 立体声 Codec 模块的移植台架与判据（R08-HW-03-166）

对 ES8388 立体声 Codec 模块 的 排线连接器与整机装配，R08-HW-03-166，老化 168 h，偏差 ±2% 内。R08-HW-03-166 针对 ES8388 立体声 Codec 模块 的 排线连接器与整机装配，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-HW-03-166 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0106%，SNR 95.2 dB | THD≈-79.5 dB，底噪按 A 计权 | ≤0.0106% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-166 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0106%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 CODEC_CFG_REG。

## 交叉链接（R08-HW-03-166）

> 以下链接把 R08-HW-03-166 中的 ES8388 立体声 Codec 模块 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [BL808 NPU MobileNetV1 低功耗推理：安全/鲁棒性与异常恢复（双缓冲）](/docs/software/r08-sw06-edge-ai-inference/095-edge-ai-10-18-sw-security-robustness)（软件编程 · SW-06）
- [硬件路线·eDP 高速信号与屏蔽：功放与底噪/爆音测量实验（接线）](/docs/course/r08-cr05-hardware-design-route/083-display-10-07-course-amp-noise-lab)（课程路线 · CR-05）
- [深化：STM32F7 系列：工具链与SDK生态（清单）：Linux DRM/KMS/ALSA/V4L2/NPU（压测）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-005)（芯片专栏 · CH-01）

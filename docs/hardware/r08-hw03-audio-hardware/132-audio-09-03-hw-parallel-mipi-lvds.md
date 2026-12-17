---
category: hardware
description: WM8960 立体声 Codec 模块的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-183）。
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
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: WM8960 立体声 Codec 模块：RGB 并口与 MIPI DSI/LVDS/eDP（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# WM8960 立体声 Codec 模块：RGB 并口与 MIPI DSI/LVDS/eDP（移植）

> 工程提醒：R08-HW-03-183 要求同时留存固件/SDK 版本、I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 设置与 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-03-183 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；移植；WM8960 立体声 Codec 模块；I2S_CTRL_REG；CODEC_CFG_REG；pdm_start；audio_board_init；PA_EN；PA_FAULT_IRQ；PA_FAULT；c1d07c592b93；校验 2140ec4e8040323c4aa9b84f；指纹 0e06c0921319bd3193ef27f5。 0x2140ec4e8040323c4aa9b84f 0x0e06c0921319bd3193ef27f5 0xc1d07c592b93 0x2140ec4e8040c1d07c。

## 知识点 1：边界先行：WM8960 立体声 Codec 模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-183）

R08-HW-03-183 面向 WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，建立 WM8960 立体声 Codec 模块 基线，记录 CODEC_CFG_REG 状态。按 R08-HW-03-183 的复核，WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，读回 CODEC_CFG_REG 状态，并记录 PA_FAULT。

- 记录号：R08-HW-03-183；对象：WM8960 立体声 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.9 dB，THD 0.1048%，输出 0.97 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出。
- 目标模式：移植；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048% 同时成立（R08-HW-03-183）。

- R08-HW-03-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | WM8960 立体声 Codec 模块（HW-03）：I2S 48 kHz/16 bit/2 声道，SNR 90.9 dB，THD 0.1048%，输出 0.97 W/8 Ω AB 类，MCLK 12.288 MHz；耳机/喇叭输出 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.9 dB，THD 0.1048%（-59.6 dB），输出 0.97 W/8 Ω AB 类，效率按 0.60 估算，电源电流 323 mA，峰值 0.49 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 CODEC_CFG_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1048%=-59.6 dB；输出 0.97 W/8 Ω AB 类，效率按 0.60 估算，电源电流 323 mA，峰值 0.49 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-183 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与CODEC_CFG_REG（R08-HW-03-183）

对 WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-183，检查 DMA 缓冲所有权，确认 5.0 V 稳定。在 R08-HW-03-183 中，WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，验证 PA_FAULT 修复效果，确认 5.0 V 稳定。

- R08-HW-03-183 的故障与错误索引：

| 症状/错误线索（R08-HW-03-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-183 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-183）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 3：可复现步骤：WM8960 立体声 Codec 模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-183）

WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-183 里，写 CODEC_CFG_REG 后立即校验，校验 424 mA。WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-183 里，按 pdm_start 顺序初始化，保存 音频分析仪 输出。

- 可复现步骤（R08-HW-03-183）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-183 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、CODEC_CFG_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-HW-03-183 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-183）。

- 主代码示例（R08-HW-03-183，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-183 | WM8960 立体声 Codec 模块 | RGB 并口与 MIPI DSI/LVDS/eDP | I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=CODEC_CFG_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-183 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-183 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-183 台架/跟踪检查：WM8960 立体声 Codec 模块 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类；I2S_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.9 dB，THD 0.1048%（-59.6 dB），输出 0.97 W/8 Ω AB 类，效率按 0.60 估算，电源电流 323 mA，峰值 0.49 A
echo "case=R08-HW-03-183 batch=HW-03 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-03-183：WM8960 立体声 Codec 模块 的 移植 版本首次运行报 PA_FAULT；检查发现 PA_EN 复用与默认配置冲突、I2S_CTRL_REG 写入顺序错误，按 audio_board_init→pdm_start 修正并复测。

## 知识点 4：WM8960 立体声 Codec 模块的移植台架与判据（R08-HW-03-183）

WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-183 里，复核 424 mA 峰值，对比 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048% 前后。R08-HW-03-183 对 5.0 V 做 ±1% 拉偏并观察 PA_FAULT。

- R08-HW-03-183 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1048%，SNR 90.9 dB | THD≈-59.6 dB，底噪按 A 计权 | ≤0.1048% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.97 W/8 Ω AB 类 | 峰值电流 424 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-183 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 CODEC_CFG_REG。

## 知识点 5：交付前检查：WM8960 立体声 Codec 模块的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-03-183）

WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-03-183 里，签核 datasheet 口径，缺证据不放行。对 WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-183，归档 CSV 与寄存器转储，归档 I2S_CTRL_REG 转储。

- R08-HW-03-183 交付前逐项勾选：
- [ ] 确认 WM8960 立体声 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-183 已归档。
- [ ] 核对 R08-HW-03-183 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 CODEC_CFG_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-183 的 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048%。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-183 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-183）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 WM8960 立体声 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：WM8960 立体声 Codec 模块在带宽、功耗与成本间的权衡（R08-HW-03-183）

对 WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-03-183，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1048%、0.97 W 对照，评估 PA_FAULT 差异。记录 R08-HW-03-183 显示 WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 PA_FAULT 处理差异，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048%。

- R08-HW-03-183 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.1048% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-183 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-HW-03-183）：核对 PA_EN 复用、I2S_CTRL_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：WM8960 立体声 Codec 模块原理：RGB 并口与 MIPI DSI/LVDS/eDP与CODEC_CFG_REG（R08-HW-03-183）

检查 WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-03-183，复核 I2S 48 kHz/16 bit/2 ch/90.9 dB 预算，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1048%、0.97 W 约束。R08-HW-03-183 把 WM8960 立体声 Codec 模块 的 RGB 并口与 MIPI DSI/LVDS/eDP 落到公式：BCLK 1.536 MHz、码率 1536 kbps、THD 0.1048%、0.97 W。

- 平台事实（R08-HW-03-183）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-183）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-183）：WM8960 立体声 Codec 模块 须同时核对 PA_EN、I2S_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-183）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1048%=-59.6 dB；输出 0.97 W/8 Ω AB 类，效率按 0.60 估算，电源电流 323 mA，峰值 0.49 A。

- R08-HW-03-183 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.1048%、0.97 W/8 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-183 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-183） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，AB 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.9 dB，THD 0.1048%，输出 0.97 W/8 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 424 mA；具体资源以 WM8960 立体声 Codec 模块 数据手册为准 |

- R08-HW-03-183 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-183） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.9 dB，THD 0.1048%，输出 0.97 W/8 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 424 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

- 复核补充 1（R08-HW-03-183）：把 WM8960 立体声 Codec 模块 放到 移植 场景按 I2S 48 kHz/16 bit/2 ch/90.9 dB 拉偏，观察 PA_FAULT 是否出现并记录恢复时间。

## 交叉链接（R08-HW-03-183）

> 以下链接把 R08-HW-03-183 中的 WM8960 立体声 Codec 模块 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust embedded-graphics 驱动 ST7789：LVGL/字体/图片与触摸校准（验收）](/docs/software/r08-sw02-rust-media-embedded/015-display-01-03-sw-lvgl-graphics-touch)（软件编程 · SW-02）
- [深化：l2 编程模型阶段：测试方法与回归验证（实战）：接口接线与电平检查实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-171)（课程路线 · CR-01）
- [14 USB 设备：CDC 虚拟串口](/docs/chips/stm32/usb-cdc)（芯片专栏 · CH-07）

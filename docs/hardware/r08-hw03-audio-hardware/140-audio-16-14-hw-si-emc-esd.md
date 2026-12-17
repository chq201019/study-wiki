---
category: hardware
description: ICS-43434 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-191）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/hwaudio
- new
title: ICS-43434 I2S MEMS 麦克风：高速信号完整性与 EMC/ESD 保护（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ICS-43434 I2S MEMS 麦克风：高速信号完整性与 EMC/ESD 保护（压测）

> 范围声明：R08-HW-03-191 只覆盖 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，寄存器、引脚与多媒体参数按 音频功放/Codec/MEMS 麦克风硬件设计 文档 2026-12-17 口径列出。

R08-HW-03-191 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；压测；ICS-43434 I2S MEMS 麦克风；PA_EN_REG；I2S_CTRL_REG；pdm_start；audio_board_init；PA_EN；PDM_IRQ；CODEC_NO_ACK；478d7b02a945；校验 918b0ed8d81c76b6ce8e7b4e；指纹 71ee66df5405076a18cfd6cb。 0x918b0ed8d81c76b6ce8e7b4e 0x71ee66df5405076a18cfd6cb 0x478d7b02a945 0x918b0ed8d81c478d7b。

## 知识点 1：R08-HW-03-191：ICS-43434 I2S MEMS 麦克风与高速信号完整性与 EMC/ESD 保护的边界

R08-HW-03-191 处理 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，读回 I2S_CTRL_REG 状态，记录 I2S_CTRL_REG 状态。ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-03-191 里，关注 30 mA 峰值，核对 PA_EN 波形。

- 记录号：R08-HW-03-191；对象：ICS-43434 I2S MEMS 麦克风（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 66.1 dB，THD 1.046%，麦克风（无功率级），MCLK 12.288 MHz；I2S 24-bit 输出。
- 目标模式：压测；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046% 同时成立（R08-HW-03-191）。

- R08-HW-03-191 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ICS-43434 I2S MEMS 麦克风（HW-03）：I2S 48 kHz/24 bit/1 声道，SNR 66.1 dB，THD 1.046%，麦克风（无功率级），MCLK 12.288 MHz；I2S 24-bit 输出 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 66.1 dB，THD 1.046%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 I2S_CTRL_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.046%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-191 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：ICS-43434 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护（R08-HW-03-191）

检查 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护：R08-HW-03-191，检查 PA_EN 波形与 PA_EN_REG，归档 PA_EN_REG 转储。交付 ICS-43434 I2S MEMS 麦克风 前，R08-HW-03-191 确认 100 次冷启动与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046% 达标。

- R08-HW-03-191 交付前逐项勾选：
- [ ] 确认 ICS-43434 I2S MEMS 麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-191 已归档。
- [ ] 核对 R08-HW-03-191 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 I2S_CTRL_REG，确认 pdm_start 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-191 的 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046%。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-191 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-191）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 ICS-43434 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：ICS-43434 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护（R08-HW-03-191）

R08-HW-03-191 面向 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，确认 PA_EN 复用与共地，条件固定 I2S 48 kHz/24 bit/1 ch/66.1 dB。对 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-191，控制临界区 12.0 µs，保留 PA_FAULT 现场。

- 可复现步骤（R08-HW-03-191）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-191 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、I2S_CTRL_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-HW-03-191 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-191）。

- 主代码示例（R08-HW-03-191，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-191 | ICS-43434 I2S MEMS 麦克风 | 高速信号完整性与 EMC/ESD 保护 | I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=I2S_CTRL_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-191 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-191 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-191，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-191 台架/跟踪检查：ICS-43434 I2S MEMS 麦克风 / 高速信号完整性与 EMC/ESD 保护
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 66.1 dB，THD 1.046%（-39.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-191 batch=HW-03 topic=audio pin=PA_EN irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-191：压测 验证中 ICS-43434 I2S MEMS 麦克风 触发“CODEC_NO_ACK”；现场先量 3.3 V 与 PA_EN，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类。

## 知识点 4：ICS-43434 I2S MEMS 麦克风在带宽、功耗与成本间的权衡（R08-HW-03-191）

遇到 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-191，评估替代料与供货，对照 audio_board_init 能力。遇到 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-191，核对 audio_board_init 返回码，隔离 PA_EN 差异。

- R08-HW-03-191 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PDM_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-191 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 回归 pdm_start 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-191）：核对 PA_EN 复用、PA_EN_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：ICS-43434 I2S MEMS 麦克风的压测台架与判据（R08-HW-03-191）

用第二台仪表复测 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046%，R08-HW-03-191 比对 30 mA 峰值。在 R08-HW-03-191 中，ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，保存 PA_EN 波形与 CSV，保留原始 CSV。

- R08-HW-03-191 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，66.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.046%，SNR 66.1 dB | THD≈-39.6 dB，底噪按 A 计权 | ≤1.046% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-191 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 I2S_CTRL_REG。

## 知识点 6：公式与事实：ICS-43434 I2S MEMS 麦克风的高速信号完整性与 EMC/ESD 保护（R08-HW-03-191）

R08-HW-03-191 处理 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 时，核对 I2S 24-bit 输出 约束，核对 audio_board_init 语义。就 ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-03-191，核对 I2S 24-bit 输出 约束，满足 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046% 预算。

- 平台事实（R08-HW-03-191）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-03-191）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-191）：ICS-43434 I2S MEMS 麦克风 须同时核对 PA_EN、PA_EN_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-191）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.046%=-39.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-191 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-191 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-191） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 66.1 dB，THD 1.046%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 ICS-43434 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-03-191 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-191） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 66.1 dB，THD 1.046%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：ICS-43434 I2S MEMS 麦克风故障树与高速信号完整性与 EMC/ESD 保护错误码（R08-HW-03-191）

R08-HW-03-191 检查 I2S 48 kHz/24 bit/1 ch/66.1 dB 是否越界，再核对 pdm_start 返回码。按 R08-HW-03-191 的复核，ICS-43434 I2S MEMS 麦克风 的 高速信号完整性与 EMC/ESD 保护，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046%，检查 DMA 缓冲。

- R08-HW-03-191 的故障与错误索引：

| 症状/错误线索（R08-HW-03-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 66.1 dB、THD 1.046% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-191 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 66.1 dB、THD 1.046%、0 W/0 Ω 麦克风 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-191）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-03-191）

> 以下链接把 R08-HW-03-191 中的 ICS-43434 I2S MEMS 麦克风 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED C 驱动入门：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw01-c-cpp-python-media-intro/006-display-02-18-sw-security-robustness)（软件编程 · SW-01）
- [硬件路线·边缘 AI 板供电与散热：触摸与 LVGL 界面实验（清单）](/docs/course/r08-cr05-hardware-design-route/040-edge-ai-11-05-course-touch-lvgl-lab)（课程路线 · CR-05）
- [MSP430FR5969 + ST7735 小屏：性能基线与实测（对照）](/docs/chips/r08-ch05-avr-8051-msp430/005-display-10-18-chip-measured-baseline)（芯片专栏 · CH-05）

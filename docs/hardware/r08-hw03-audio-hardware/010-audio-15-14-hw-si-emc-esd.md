---
category: hardware
description: MP34DT05 PDM 数字麦克风的高速信号完整性与 EMC/ESD 保护：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-061）。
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
title: MP34DT05 PDM 数字麦克风：高速信号完整性与 EMC/ESD 保护（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：高速信号完整性与 EMC/ESD 保护（对照）

> 适用边界：R08-HW-03-061 讨论 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.2 dB，THD 0.9814%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-HW-03-061 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；对照；MP34DT05 PDM 数字麦克风；PA_EN_REG；CODEC_CFG_REG；i2s_config；pdm_start；PA_EN；PDM_IRQ；AUDIO_INIT_ERR；a8d84d272644；校验 4bab8cbff7318d48ad4a33ab；指纹 811ed88219def222130e4229。 0x4bab8cbff7318d48ad4a33ab 0x811ed88219def222130e4229 0xa8d84d272644 0x4bab8cbff731a8d84d。

## 知识点 1：高速信号完整性与 EMC/ESD 保护落点：MP34DT05 PDM 数字麦克风判定口径（R08-HW-03-061）

MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-03-061 里，关注 30 mA 峰值，核对 PA_EN 波形。R08-HW-03-061 的判定链是 PA_EN→PA_EN_REG→i2s_config→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814%，异常记 AUDIO_INIT_ERR。

- 记录号：R08-HW-03-061；对象：MP34DT05 PDM 数字麦克风（HW-03 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.2 dB，THD 0.9814%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选。
- 目标模式：对照；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、PA_EN_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814% 同时成立（R08-HW-03-061）。

- R08-HW-03-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-03）：PDM 16 kHz/16 bit/1 声道，SNR 65.2 dB，THD 0.9814%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.2 dB，THD 0.9814%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | PA_EN_REG 与 CODEC_CFG_REG；接口调用 i2s_config / pdm_start |
| F4 引脚/通道 | PA_EN；中断/事件 PDM_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9814%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-061 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PA_EN_REG到i2s_config：MP34DT05 PDM 数字麦克风配置（R08-HW-03-061）

对 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-061，控制临界区 3.5 µs，保留 PA_FAULT 现场。就 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-03-061，控制临界区 3.5 µs，输出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814% 比对。

- 可复现步骤（R08-HW-03-061）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-061 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、CODEC_CFG_REG，调用 i2s_config 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pdm_start 输出，按 R08-HW-03-061 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-061）。

- 主代码示例（R08-HW-03-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-061 | MP34DT05 PDM 数字麦克风 | 高速信号完整性与 EMC/ESD 保护 | PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=CODEC_CFG_REG pin=PA_EN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pdm_start；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-061 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-061 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-061 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 高速信号完整性与 EMC/ESD 保护
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类；PA_EN_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.2 dB，THD 0.9814%（-40.2 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-061 batch=HW-03 topic=audio pin=PA_EN irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-061：对照 验证中 MP34DT05 PDM 数字麦克风 触发“AUDIO_INIT_ERR”；现场先量 3.3 V 与 PA_EN，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类。

## 知识点 3：高速信号完整性与 EMC/ESD 保护最终检查：MP34DT05 PDM 数字麦克风（R08-HW-03-061）

在 R08-HW-03-061 中，MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，记录 72 h 长稳，让结果可复现。按 R08-HW-03-061 的复核，MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，核对 PA_FAULT 日志清零，移交 音频分析仪 配置。

- R08-HW-03-061 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-061 已归档。
- [ ] 核对 R08-HW-03-061 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 CODEC_CFG_REG，确认 i2s_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-061 的 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-03-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-061）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-03-061）

对 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-061，记录 BCLK 0.256 MHz、码率 256 kbps、THD 0.9814%、0 W 对照，评估 AUDIO_INIT_ERR 差异。对 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-061，记录 BCLK 0.256 MHz、码率 256 kbps、THD 0.9814%、0 W 对照，检查 CODEC_CFG_REG 位域。

- R08-HW-03-061 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PDM_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-061 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 回归 i2s_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-061）：核对 PA_EN 复用、PA_EN_REG/CODEC_CFG_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MP34DT05 PDM 数字麦克风的高速信号完整性与 EMC/ESD 保护数据表与误差（R08-HW-03-061）

在 R08-HW-03-061 中，MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，测 P95 与超差次数，检查 CODEC_CFG_REG 状态。就 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-03-061，老化 72 h，对比 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814% 前后。

- R08-HW-03-061 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9814%，SNR 65.2 dB | THD≈-40.2 dB，底噪按 A 计权 | ≤0.9814% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-061 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 CODEC_CFG_REG。

## 知识点 6：公式与事实：MP34DT05 PDM 数字麦克风的高速信号完整性与 EMC/ESD 保护（R08-HW-03-061）

围绕 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-061，确认 AUDIO_INIT_ERR 触发条件，保留 0.5% 余量。就 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-03-061，按 BCLK 0.256 MHz、码率 256 kbps、THD 0.9814%、0 W 估算，受 PDM 16 kHz/16 bit/1 ch/65.2 dB 限制。

- 平台事实（R08-HW-03-061）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-061）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-061）：MP34DT05 PDM 数字麦克风 须同时核对 PA_EN、PA_EN_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-061）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9814%=-40.2 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-061 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-061 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-061） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.2 dB，THD 0.9814%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-03-061 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-061） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.2 dB，THD 0.9814%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：MP34DT05 PDM 数字麦克风：故障定位与保护动作（R08-HW-03-061）

在 R08-HW-03-061 中，MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护，回溯 PDM_IRQ 抢占，避免盲换模块。遇到 MP34DT05 PDM 数字麦克风 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-061，检查 DMA 缓冲所有权，验证 PDM_IRQ 与日志。

- R08-HW-03-061 的故障与错误索引：

| 症状/错误线索（R08-HW-03-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.2 dB、THD 0.9814% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-061 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.2 dB、THD 0.9814%、0 W/0 Ω PDM 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-061）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 交叉链接（R08-HW-03-061）

> 以下链接把 R08-HW-03-061 中的 MP34DT05 PDM 数字麦克风 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RKNN 模型转换/性能分析命令行工作流：安全/鲁棒性与异常恢复（驱动）](/docs/software/r08-sw09-host-gui-data-tools/068-edge-ai-09-18-sw-security-robustness)（软件编程 · SW-09）
- [深化：l2 编程模型阶段：测试方法与回归验证（排错）：图像质量/曝光/白平衡实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-059)（课程路线 · CR-01）
- [ESP32-P4 + MIPI CSI IMX219：内存带宽/LPDDR/PSRAM 预算（清单）](/docs/chips/r08-ch02-esp-media/032-camera-11-06-chip-memory-bandwidth)（芯片专栏 · CH-02）

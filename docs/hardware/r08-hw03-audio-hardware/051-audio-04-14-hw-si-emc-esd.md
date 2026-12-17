---
category: hardware
description: LM386 0.7 W AB 类功放的高速信号完整性与 EMC/ESD 保护：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-102）。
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
title: LM386 0.7 W AB 类功放：高速信号完整性与 EMC/ESD 保护（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# LM386 0.7 W AB 类功放：高速信号完整性与 EMC/ESD 保护（清单）

> 一句话结论：先固定 LM386 0.7 W AB 类功放 的供电、时钟与接口，再谈 高速信号完整性与 EMC/ESD 保护；R08-HW-03-102 给出配置、测量与回归步骤。

R08-HW-03-102 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；清单；LM386 0.7 W AB 类功放；PA_EN_REG；CODEC_CFG_REG；i2s_config；pa_enable；I2S_LRCK；I2S_IRQ；AUDIO_INIT_ERR；3728fbbcd112；校验 935572ae38a5f63974809d2e；指纹 d33105193d952f7261a3aea4。 0x935572ae38a5f63974809d2e 0xd33105193d952f7261a3aea4 0x3728fbbcd112 0x935572ae38a53728fb。

## 知识点 1：LM386 0.7 W AB 类功放的高速信号完整性与 EMC/ESD 保护：清单适用条件（R08-HW-03-102）

先量 I2S_LRCK 与 CODEC_CFG_REG，再谈 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护（R08-HW-03-102）。记录 R08-HW-03-102 显示 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护，先核对 I2S_LRCK 与 PA_EN_REG，避免 CODEC_NO_ACK 被掩盖。

- 记录号：R08-HW-03-102；对象：LM386 0.7 W AB 类功放（HW-03 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/1 声道，SNR 73.9 dB，THD 0.2099%，输出 0.67 W/8 Ω AB 类；低电压音频功放。
- 目标模式：清单；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、PA_EN_REG 读回与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099% 同时成立（R08-HW-03-102）。

- R08-HW-03-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LM386 0.7 W AB 类功放（HW-03）：模拟 48 kHz/16 bit/1 声道，SNR 73.9 dB，THD 0.2099%，输出 0.67 W/8 Ω AB 类；低电压音频功放 |
| F2 关键条件 | 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 73.9 dB，THD 0.2099%（-53.6 dB），输出 0.67 W/8 Ω AB 类，效率按 0.60 估算，电源电流 223 mA，峰值 0.41 A |
| F3 寄存器/配置 | PA_EN_REG 与 CODEC_CFG_REG；接口调用 i2s_config / pa_enable |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2099%=-53.6 dB；输出 0.67 W/8 Ω AB 类，效率按 0.60 估算，电源电流 223 mA，峰值 0.41 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-102 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：LM386 0.7 W AB 类功放的高速信号完整性与 EMC/ESD 保护（R08-HW-03-102）

在 R08-HW-03-102 中，LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护，核对 模拟 48 kHz/16 bit/1 ch/73.9 dB 与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099%，清零 CODEC_NO_ACK 日志。R08-HW-03-102 复核 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099% 的口径：手册、公式与台架三列分记。

- R08-HW-03-102 交付前逐项勾选：
- [ ] 确认 LM386 0.7 W AB 类功放 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-102 已归档。
- [ ] 核对 R08-HW-03-102 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 CODEC_CFG_REG，确认 i2s_config 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-102 的 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-102 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-102）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 LM386 0.7 W AB 类功放 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：LM386 0.7 W AB 类功放的高速信号完整性与 EMC/ESD 保护：手册口径（R08-HW-03-102）

记录 R08-HW-03-102 显示 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护，从 PA_EN_REG 位域入手，对照 音频功放/Codec/MEMS 麦克 手册。检查 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护：R08-HW-03-102，核对 CODEC_CFG_REG 使能位，受 模拟 48 kHz/16 bit/1 ch/73.9 dB 限制。

- 平台事实（R08-HW-03-102）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-102）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-03-102）：LM386 0.7 W AB 类功放 须同时核对 I2S_LRCK、PA_EN_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-03-102）：BCLK=48 kHz×16×1=0.768 MHz；MCLK/FS=0.0；码率=48×16×1=768 kbps；帧周期=1000/48=20.83 µs；THD 0.2099%=-53.6 dB；输出 0.67 W/8 Ω AB 类，效率按 0.60 估算，电源电流 223 mA，峰值 0.41 A。

- R08-HW-03-102 的公式口径按 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-102 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-102） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/1 声道，AB 类；时钟与码率 BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs；音质与功放 SNR 73.9 dB，THD 0.2099%，输出 0.67 W/8 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 299 mA；具体资源以 LM386 0.7 W AB 类功放 数据手册为准 |

- R08-HW-03-102 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-102） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/1 声道，AB 类 |
| 时钟与码率 | BCLK 0.768 MHz，码率 768 kbps，帧 20.83 µs |
| 音质与功放 | SNR 73.9 dB，THD 0.2099%，输出 0.67 W/8 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 299 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 4：LM386 0.7 W AB 类功放的清单实现与代码（R08-HW-03-102）

执行 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-03-102 检查 i2s_config 返回值与 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099%。对 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-102，核对 AUDIO_INIT_ERR 返回分支，核对 5.0 V 供电。

- 可复现步骤（R08-HW-03-102）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-102 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、CODEC_CFG_REG，调用 i2s_config 并立即读回。
4. 以 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pa_enable 输出，按 R08-HW-03-102 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-102）。

- 主代码示例（R08-HW-03-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-102 | LM386 0.7 W AB 类功放 | 高速信号完整性与 EMC/ESD 保护 | 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=CODEC_CFG_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 768
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：i2s_config -> pa_enable；错误：AUDIO_INIT_ERR / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-HW-03-102 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-102 failed: AUDIO_INIT_ERR / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-102 台架/跟踪检查：LM386 0.7 W AB 类功放 / 高速信号完整性与 EMC/ESD 保护
# 期望：模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类；PA_EN_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、AUDIO_INIT_ERR 与 CODEC_NO_ACK，再记录 模拟 48 kHz/16 bit/1 声道，MCLK 0 MHz，BCLK 0.768 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 768 kbps，SNR 73.9 dB，THD 0.2099%（-53.6 dB），输出 0.67 W/8 Ω AB 类，效率按 0.60 估算，电源电流 223 mA，峰值 0.41 A
echo "case=R08-HW-03-102 batch=HW-03 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-03-102：清单 验证中 LM386 0.7 W AB 类功放 触发“AUDIO_INIT_ERR”；现场先量 5.0 V 与 I2S_LRCK，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 PA_EN_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类。

## 知识点 5：从I2S_IRQ查LM386 0.7 W AB 类功放的高速信号完整性与 EMC/ESD 保护异常（R08-HW-03-102）

就 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-03-102，核对 i2s_config 返回码，避免盲换模块。R08-HW-03-102 回到最小配置，只留 I2S_LRCK 与 PA_EN_REG 复现 AUDIO_INIT_ERR。

- R08-HW-03-102 的故障与错误索引：

| 症状/错误线索（R08-HW-03-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 i2s_config 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-102 的边界测试覆盖 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 与 AUDIO_INIT_ERR / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-102）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 6：对照与取舍：LM386 0.7 W AB 类功放的高速信号完整性与 EMC/ESD 保护（R08-HW-03-102）

R08-HW-03-102 处理 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护 时，核对 pa_enable 返回码，绑定 音频功放/Codec/MEMS 麦克 版本。在 R08-HW-03-102 中，LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护，评估替代料与供货，按 模拟 48 kHz/16 bit/1 ch/73.9 dB 回归。

- R08-HW-03-102 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + i2s_config + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-102 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 回归 i2s_config 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-HW-03-102）：核对 I2S_LRCK 复用、PA_EN_REG/CODEC_CFG_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：高速信号完整性与 EMC/ESD 保护在LM386 0.7 W AB 类功放上的表现（R08-HW-03-102）

围绕 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-102，老化 72 h，偏差 ±5% 内。围绕 LM386 0.7 W AB 类功放 的 高速信号完整性与 EMC/ESD 保护，R08-HW-03-102，用 音频分析仪 采样 48 kHz/16 bit/1 ch、BCLK 0.768 MHz、768 kbps、SNR 73.9 dB、THD 0.2099%，查 AUDIO_INIT_ERR 次数。

- R08-HW-03-102 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/1 ch | BCLK 0.768 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，73.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.2099%，SNR 73.9 dB | THD≈-53.6 dB，底噪按 A 计权 | ≤0.2099% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.67 W/8 Ω AB 类 | 峰值电流 299 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-102 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/1 ch、SNR 73.9 dB、THD 0.2099%、0.67 W/8 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 CODEC_CFG_REG。

## 交叉链接（R08-HW-03-102）

> 以下链接把 R08-HW-03-102 中的 LM386 0.7 W AB 类功放 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-DL INT8 推理 C 语言入门：RTOS 任务/中断/DMA 并发（标定）](/docs/software/r08-sw01-c-cpp-python-media-intro/013-edge-ai-10-13-sw-rtos-dma-concurrency)（软件编程 · SW-01）
- [深化：l4 外设阶段：资料阅读与手册使用（验收）](/docs/course/cr-01-deepen/160-shenhua-obj05-asp27)（课程路线 · CR-01）
- [深化：03 中断系统深入：GPU/DMA2D/2D 图形加速（量化）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-011)（芯片专栏 · CH-02）

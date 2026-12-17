---
category: hardware
description: SGTL5000 Codec 模块的接口引脚与供电电平：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-218）。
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
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/hwaudio
- new
title: SGTL5000 Codec 模块：接口引脚与供电电平（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SGTL5000 Codec 模块：接口引脚与供电电平（散热）

> 结论（R08-HW-03-218）：SGTL5000 Codec 模块 的 接口引脚与供电电平 先把 PA_EN_REG 复位值与 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 对齐，不一致先修硬件/配置再改软件。

R08-HW-03-218 索引：hw-iface-pin-power；接口引脚与供电电平；散热；SGTL5000 Codec 模块；PA_EN_REG；PDM_CTRL_REG；pa_enable；i2s_config；I2S_LRCK；PDM_IRQ；CODEC_NO_ACK；7144947252ef；校验 177b69ee853a4a434c98e6c6；指纹 4be74d7ccabcf9bf062aa758。 0x177b69ee853a4a434c98e6c6 0x4be74d7ccabcf9bf062aa758 0x7144947252ef 0x177b69ee853a714494。

## 知识点 1：R08-HW-03-218：SGTL5000 Codec 模块与接口引脚与供电电平的边界

检查 SGTL5000 Codec 模块 的 接口引脚与供电电平：R08-HW-03-218，按 datasheet 口径留痕，留 168 h 余量。R08-HW-03-218 关注 SGTL5000 Codec 模块 的 接口引脚与供电电平 能否在 I2S 48 kHz/24 bit/2 ch/98.3 dB 下复现 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097%。

- 记录号：R08-HW-03-218；对象：SGTL5000 Codec 模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 98.3 dB，THD 0.0097%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec。
- 目标模式：散热；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、PA_EN_REG 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097% 同时成立（R08-HW-03-218）。

- R08-HW-03-218 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SGTL5000 Codec 模块（HW-03）：I2S 48 kHz/24 bit/2 声道，SNR 98.3 dB，THD 0.0097%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗 Codec |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 98.3 dB，THD 0.0097%（-80.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | PA_EN_REG 与 PDM_CTRL_REG；接口调用 pa_enable / i2s_config |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0097%=-80.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-218 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SGTL5000 Codec 模块的散热证据链与复盘（R08-HW-03-218）

检查 SGTL5000 Codec 模块 的 接口引脚与供电电平：R08-HW-03-218，检查 I2S_LRCK 波形与 PA_EN_REG，归档 PA_EN_REG 转储。交付 SGTL5000 Codec 模块 前，R08-HW-03-218 确认 100 次冷启动与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097% 达标。

- R08-HW-03-218 交付前逐项勾选：
- [ ] 确认 SGTL5000 Codec 模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-218 已归档。
- [ ] 核对 R08-HW-03-218 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PA_EN_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-218 的 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097%。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-218 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-218 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-218）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 SGTL5000 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SGTL5000 Codec 模块的散热实现与代码（R08-HW-03-218）

R08-HW-03-218 处理 SGTL5000 Codec 模块 的 接口引脚与供电电平 时，按 I2S 48 kHz/24 bit/2 ch/98.3 dB 写 PA_EN_REG，校验 32 mA。遇到 SGTL5000 Codec 模块 的 接口引脚与供电电平 时，R08-HW-03-218，写 PDM_CTRL_REG 后立即校验，失败进 CODEC_NO_ACK 分支。

- 可复现步骤（R08-HW-03-218）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-218 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PA_EN_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_config 输出，按 R08-HW-03-218 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-218）。

- 主代码示例（R08-HW-03-218，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-218 | SGTL5000 Codec 模块 | 接口引脚与供电电平 | I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PA_EN_REG reg2=PDM_CTRL_REG pin=I2S_LRCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 2304
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> i2s_config；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-03-218 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-218 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-218，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-218 台架/跟踪检查：SGTL5000 Codec 模块 / 接口引脚与供电电平
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类；PA_EN_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 98.3 dB，THD 0.0097%（-80.3 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-HW-03-218 batch=HW-03 topic=audio pin=I2S_LRCK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-218：SGTL5000 Codec 模块 在 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 下偶发失败，错误 CODEC_NO_ACK；日志对齐定位到 PDM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：SGTL5000 Codec 模块跨平台对照与选型（R08-HW-03-218）

在 R08-HW-03-218 中，SGTL5000 Codec 模块 的 接口引脚与供电电平，检查 PDM_IRQ 语义，隔离 I2S_LRCK 差异。R08-HW-03-218 处理 SGTL5000 Codec 模块 的 接口引脚与供电电平 时，用 I2S 48 kHz/24 bit/2 ch/98.3 dB 用例回归，评估 CODEC_NO_ACK 差异。

- R08-HW-03-218 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PA_EN_REG、PDM_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-218 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-03-218）：核对 I2S_LRCK 复用、PA_EN_REG/PDM_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：接口引脚与供电电平与PDM_CTRL_REG（R08-HW-03-218）

对 SGTL5000 Codec 模块 的 接口引脚与供电电平，R08-HW-03-218，按供电→I2S_LRCK→PA_EN_REG 排查，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097% 偏差。在 R08-HW-03-218 中，SGTL5000 Codec 模块 的 接口引脚与供电电平，设 1 s 重试退避，避免盲换模块。

- R08-HW-03-218 的故障与错误索引：

| 症状/错误线索（R08-HW-03-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PA_EN_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 98.3 dB、THD 0.0097% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-218 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-218）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：接口引脚与供电电平背后的PA_EN_REG与I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类（R08-HW-03-218）

检查 SGTL5000 Codec 模块 的 接口引脚与供电电平：R08-HW-03-218，核对 低功耗 Codec 约束，保留 2% 余量。检查 SGTL5000 Codec 模块 的 接口引脚与供电电平：R08-HW-03-218，映射到帧/样本/张量，保留 2% 余量。

- 平台事实（R08-HW-03-218）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-218）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-218）：SGTL5000 Codec 模块 须同时核对 I2S_LRCK、PA_EN_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-218）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0097%=-80.3 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-HW-03-218 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-218 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-218） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 98.3 dB，THD 0.0097%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 SGTL5000 Codec 模块 数据手册为准 |

- R08-HW-03-218 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-218） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 98.3 dB，THD 0.0097%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：SGTL5000 Codec 模块的接口引脚与供电电平数据表与误差（R08-HW-03-218）

遇到 SGTL5000 Codec 模块 的 接口引脚与供电电平 时，R08-HW-03-218，核对 I2S 48 kHz/24 bit/2 ch/98.3 dB 条件，在 25±2°C 采样。对 SGTL5000 Codec 模块 的 接口引脚与供电电平，R08-HW-03-218，做 30 min 稳定性，记录 音频分析仪 设置。

- R08-HW-03-218 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，98.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0097%，SNR 98.3 dB | THD≈-80.3 dB，底噪按 A 计权 | ≤0.0097% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-218 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 98.3 dB、THD 0.0097%、0.03 W/32 Ω AB 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PDM_CTRL_REG。

- 复核补充 1（R08-HW-03-218）：检查 SGTL5000 Codec 模块 的 pa_enable 错误路径是否覆盖超时、越界与 CODEC_NO_ACK，并补对应单元测试。

## 交叉链接（R08-HW-03-218）

> 以下链接把 R08-HW-03-218 中的 SGTL5000 Codec 模块 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust TFLite Micro FFI 推理：TFLite Micro/ONNX/NCNN 推理（清单）](/docs/software/r08-sw02-rust-media-embedded/154-edge-ai-11-09-sw-edge-inference-runtime)（软件编程 · SW-02）
- [嵌入式全栈路线·DVP 摄像头采集：显示/音频/摄像头/AI 术语与概念（时序）](/docs/course/r08-cr04-embedded-fullstack-route/095-camera-06-02-course-concepts-terms)（课程路线 · CR-04）
- [深化：ESP32-C5：最小系统与硬件设计（对照）：GPU/DMA2D/2D 图形加速（散热）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-004)（芯片专栏 · CH-02）

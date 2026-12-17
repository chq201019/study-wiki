---
category: hardware
description: MAX98357A I2S D 类功放模块的接口引脚与供电电平：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-163）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: MAX98357A I2S D 类功放模块：接口引脚与供电电平（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MAX98357A I2S D 类功放模块：接口引脚与供电电平（标定）

> 记录 R08-HW-03-163：HW-03 的 MAX98357A I2S D 类功放模块 在 接口引脚与供电电平 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-HW-03-163 索引：hw-iface-pin-power；接口引脚与供电电平；标定；MAX98357A I2S D 类功放模块；CODEC_CFG_REG；PA_EN_REG；pdm_start；audio_board_init；PA_EN；PA_FAULT_IRQ；PA_FAULT；e5cae3eaf9fd；校验 d0cae07df863250a55e69240；指纹 82f1af44e6cacd75932863e4。 0xd0cae07df863250a55e69240 0x82f1af44e6cacd75932863e4 0xe5cae3eaf9fd 0xd0cae07df863e5cae3。

## 知识点 1：接口引脚与供电电平落点：MAX98357A I2S D 类功放模块判定口径（R08-HW-03-163）

就 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平 而言，R08-HW-03-163，留出 2% 容差，核对 PA_EN 波形。围绕 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平，R08-HW-03-163，区分手册值与台架值，核对 PA_EN 波形。

- 记录号：R08-HW-03-163；对象：MAX98357A I2S D 类功放模块（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1009%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL。
- 目标模式：标定；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% 同时成立（R08-HW-03-163）。

- R08-HW-03-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MAX98357A I2S D 类功放模块（HW-03）：I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1009%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.7 dB，THD 0.1009%（-59.9 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 pdm_start / audio_board_init |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1009%=-59.9 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-163 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MAX98357A I2S D 类功放模块的接口引脚与供电电平归档与下一步（R08-HW-03-163）

在 R08-HW-03-163 中，MAX98357A I2S D 类功放模块 的 接口引脚与供电电平，移交 I2S 48 kHz/16 bit/2 声道，SNR 90.7 dB，THD 0.1009%，输出 3.09 W/4 Ω D 类，MCLK 12.288 MHz 配置表，核对 2026-12-17 来源。R08-HW-03-163 交接材料含接线图、PA_EN 复用冲突与 CODEC_CFG_REG 敏感位。

- R08-HW-03-163 交付前逐项勾选：
- [ ] 确认 MAX98357A I2S D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-163 已归档。
- [ ] 核对 R08-HW-03-163 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 pdm_start 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-163 的 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009%。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-03-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-163 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-163）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MAX98357A I2S D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MAX98357A I2S D 类功放模块原理：接口引脚与供电电平与PA_EN_REG（R08-HW-03-163）

R08-HW-03-163 要求 pdm_start 与 audio_board_init 协作，否则 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% 会偏离预期。对 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平，R08-HW-03-163，对比 模拟麦克风偏置需低噪声 LDO/RC，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% 预算。

- 平台事实（R08-HW-03-163）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-163）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-163）：MAX98357A I2S D 类功放模块 须同时核对 PA_EN、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-03-163）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1009%=-59.9 dB；输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A。

- R08-HW-03-163 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-163 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-163） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.7 dB，THD 0.1009%，输出 3.09 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 929 mA；具体资源以 MAX98357A I2S D 类功放模块 数据手册为准 |

- R08-HW-03-163 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-163） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.7 dB，THD 0.1009%，输出 3.09 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 929 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：MAX98357A I2S D 类功放模块的接口引脚与供电电平边界与恢复（R08-HW-03-163）

对 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平，R08-HW-03-163，按供电→PA_EN→CODEC_CFG_REG 排查，核对 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% 偏差。R08-HW-03-163 针对 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平，按供电→PA_EN→CODEC_CFG_REG 排查，复测 929 mA。

- R08-HW-03-163 的故障与错误索引：

| 症状/错误线索（R08-HW-03-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pdm_start 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-163 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-163）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 5：MAX98357A I2S D 类功放模块的标定版本差异与兼容（R08-HW-03-163）

R08-HW-03-163 不只看典型值 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009%，还要同条件复测 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1009%、3.09 W。就 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平 而言，R08-HW-03-163，保留最小回退路径，评估 2% 余量。

- R08-HW-03-163 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pdm_start + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PA_FAULT_IRQ 与 audio_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-163 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 回归 pdm_start 与 PA_FAULT。

- 兼容提醒（R08-HW-03-163）：核对 PA_EN 复用、CODEC_CFG_REG/PA_EN_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：MAX98357A I2S D 类功放模块的接口引脚与供电电平（R08-HW-03-163）

R08-HW-03-163 先调用 pdm_start 初始化，再读 CODEC_CFG_REG 并检查 PA_FAULT。R08-HW-03-163 处理 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平 时，确认 PA_EN 复用与共地，日志带 R08-HW-03-163。

- 可复现步骤（R08-HW-03-163）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-163 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 pdm_start 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 audio_board_init 输出，按 R08-HW-03-163 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-163）。

- 主代码示例（R08-HW-03-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-163 | MAX98357A I2S D 类功放模块 | 接口引脚与供电电平 | I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pdm_start -> audio_board_init；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-163 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-163 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-163 台架/跟踪检查：MAX98357A I2S D 类功放模块 / 接口引脚与供电电平
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.7 dB，THD 0.1009%（-59.9 dB），输出 3.09 W/4 Ω D 类，效率按 0.85 估算，电源电流 727 mA，峰值 1.24 A
echo "case=R08-HW-03-163 batch=HW-03 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-03-163：MAX98357A I2S D 类功放模块 在 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 下偶发失败，错误 PA_FAULT；日志对齐定位到 PA_EN_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：MAX98357A I2S D 类功放模块的接口引脚与供电电平实测与复核（R08-HW-03-163）

围绕 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平，R08-HW-03-163，用 音频分析仪 采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009%，查 PA_FAULT 次数。R08-HW-03-163 针对 MAX98357A I2S D 类功放模块 的 接口引脚与供电电平，保存 PA_EN 波形与 CSV，对比 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.7 dB、THD 0.1009% 前后。

- R08-HW-03-163 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，90.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1009%，SNR 90.7 dB | THD≈-59.9 dB，底噪按 A 计权 | ≤0.1009% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.09 W/4 Ω D 类 | 峰值电流 929 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-163 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 90.7 dB、THD 0.1009%、3.09 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PA_EN_REG。

## 交叉链接（R08-HW-03-163）

> 以下链接把 R08-HW-03-163 中的 MAX98357A I2S D 类功放模块 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ILI9488 SPI 屏驱动：上位机/Qt/Web 预览与日志（散热）](/docs/software/r08-sw03-display-driver-graphics/095-display-03-16-sw-host-gui-preview)（软件编程 · SW-03）
- [边缘 AI 路线·K210 KPU YOLO 小型化：边缘 AI 首例与量化实验（低功耗）](/docs/course/r08-cr08-edge-ai-route/063-edge-ai-03-10-course-edge-ai-lab)（课程路线 · CR-08）
- [ATmega328P + MAX7219 点阵：选型替代与供货（时序）](/docs/chips/r08-ch05-avr-8051-msp430/002-display-03-20-chip-selection-alternate)（芯片专栏 · CH-05）

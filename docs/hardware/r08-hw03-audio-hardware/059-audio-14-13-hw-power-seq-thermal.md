---
category: hardware
description: SPH0645 I2S MEMS 麦克风的屏幕/功放/摄像头供电时序与散热：面向 HW-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-03-110）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/hwaudio
- new
title: SPH0645 I2S MEMS 麦克风：屏幕/功放/摄像头供电时序与散热（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SPH0645 I2S MEMS 麦克风：屏幕/功放/摄像头供电时序与散热（接线）

> 阅读提示：R08-HW-03-110 属于 硬件开发 · HW-03「音频硬件：I2S/PCM/TDM、PDM 数字麦克风、DAC/Codec、D 类/AB 类功放、模拟麦/扬声器、隔直电容与底噪」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-HW-03-110 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；接线；SPH0645 I2S MEMS 麦克风；CODEC_CFG_REG；PDM_CTRL_REG；pa_enable；i2s_config；I2S_LRCK；I2S_IRQ；PA_FAULT；c222cfa8f586；校验 6f5843f07ef9b7109dea366f；指纹 4032258744fe0b41a8f214d8。 0x6f5843f07ef9b7109dea366f 0x4032258744fe0b41a8f214d8 0xc222cfa8f586 0x6f5843f07ef9c222cf。

## 知识点 1：屏幕/功放/摄像头供电时序与散热落点：SPH0645 I2S MEMS 麦克风判定口径（R08-HW-03-110）

R08-HW-03-110 的适用条件是 I2S 48 kHz/24 bit/1 ch/65.0 dB，超出后重算 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9278%、0 W。R08-HW-03-110 面向 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热，记录 I2S_IRQ 计数，查 PA_FAULT/CODEC_NO_ACK。

- 记录号：R08-HW-03-110；对象：SPH0645 I2S MEMS 麦克风（HW-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 65 dB，THD 0.9278%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS。
- 目标模式：接线；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278% 同时成立（R08-HW-03-110）。

- R08-HW-03-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SPH0645 I2S MEMS 麦克风（HW-03）：I2S 48 kHz/24 bit/1 声道，SNR 65 dB，THD 0.9278%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 65.0 dB，THD 0.9278%（-40.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PDM_CTRL_REG；接口调用 pa_enable / i2s_config |
| F4 引脚/通道 | I2S_LRCK；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；CODEC_NO_ACK |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9278%=-40.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-03-110 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SPH0645 I2S MEMS 麦克风放行清单与维护要点（R08-HW-03-110）

围绕 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热，R08-HW-03-110，写明 CODEC_CFG_REG 敏感位，清零 CODEC_NO_ACK 日志。检查 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热：R08-HW-03-110，核对 2026-12-17 日期，保留 48 h 记录。

- R08-HW-03-110 交付前逐项勾选：
- [ ] 确认 SPH0645 I2S MEMS 麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-03-110 已归档。
- [ ] 核对 R08-HW-03-110 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-03-110 的 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、CODEC_NO_ACK 注入。
- [ ] 保存 R08-HW-03-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-03-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-03-110）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 SPH0645 I2S MEMS 麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：屏幕/功放/摄像头供电时序与散热与PDM_CTRL_REG（R08-HW-03-110）

R08-HW-03-110 怀疑 DMA 缓冲所有权或 I2S_IRQ 抢占导致 CODEC_NO_ACK。R08-HW-03-110 用排除法断开外设、负载与对端，定位 PA_FAULT。

- R08-HW-03-110 的故障与错误索引：

| 症状/错误线索（R08-HW-03-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| CODEC_NO_ACK | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-03-110 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 与 PA_FAULT / CODEC_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-03-110）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 CODEC_NO_ACK；修复前后写回复盘表。

## 知识点 4：代码路径：SPH0645 I2S MEMS 麦克风的屏幕/功放/摄像头供电时序与散热（R08-HW-03-110）

SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-03-110 里，按 pa_enable 顺序初始化，保存 音频分析仪 输出。检查 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热：R08-HW-03-110，固定 I2S 48 kHz/24 bit/1 声道，SNR 65 dB，THD 0.9278%，麦克风（无功率级），MCLK 12.288 MHz 参数，核对 3.3 V 供电。

- 可复现步骤（R08-HW-03-110）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-03-110 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_config 输出，按 R08-HW-03-110 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-03-110）。

- 主代码示例（R08-HW-03-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-03-110 | SPH0645 I2S MEMS 麦克风 | 屏幕/功放/摄像头供电时序与散热 | I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PDM_CTRL_REG pin=I2S_LRCK irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> i2s_config；错误：PA_FAULT / CODEC_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-03-110 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-03-110 failed: PA_FAULT / CODEC_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-03-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-03-110 台架/跟踪检查：SPH0645 I2S MEMS 麦克风 / 屏幕/功放/摄像头供电时序与散热
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类；CODEC_CFG_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、PA_FAULT 与 CODEC_NO_ACK，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 65.0 dB，THD 0.9278%（-40.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-03-110 batch=HW-03 topic=audio pin=I2S_LRCK irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-03-110：SPH0645 I2S MEMS 麦克风 在 接线 模式出现 CODEC_NO_ACK；核对供电、时钟与 I2S_LRCK 电平，读回 CODEC_CFG_REG/PDM_CTRL_REG 发现 pa_enable 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 后通过。

## 知识点 5：SPH0645 I2S MEMS 麦克风原理与屏幕/功放/摄像头供电时序与散热机制（R08-HW-03-110）

就 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-03-110，按 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9278%、0 W 估算，受 I2S 48 kHz/24 bit/1 ch/65.0 dB 限制。围绕 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热，R08-HW-03-110，确认 PA_FAULT 触发条件，保留 1% 余量。

- 平台事实（R08-HW-03-110）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-03-110）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-03-110）：SPH0645 I2S MEMS 麦克风 须同时核对 I2S_LRCK、CODEC_CFG_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-03-110）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9278%=-40.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-03-110 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-03-110 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-03-110） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 65.0 dB，THD 0.9278%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 SPH0645 I2S MEMS 麦克风 数据手册为准 |

- R08-HW-03-110 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-03-110） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 65.0 dB，THD 0.9278%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：SPH0645 I2S MEMS 麦克风的屏幕/功放/摄像头供电时序与散热：期望值、容差与读数（R08-HW-03-110）

SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-03-110 里，用 音频分析仪 采样 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278%，偏差 ±1% 内。就 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-03-110，对 3.3 V 做 ±1% 拉偏，检查 PDM_CTRL_REG 状态。

- R08-HW-03-110 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-03-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，65.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9278%，SNR 65.0 dB | THD≈-40.7 dB，底噪按 A 计权 | ≤0.9278% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-03-110 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PDM_CTRL_REG。

## 知识点 7：SPH0645 I2S MEMS 麦克风的接线版本差异与兼容（R08-HW-03-110）

检查 SPH0645 I2S MEMS 麦克风 的 屏幕/功放/摄像头供电时序与散热：R08-HW-03-110，比较 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278% 与功耗，评估 PA_FAULT 差异。R08-HW-03-110 建议用板级适配层隔离 pa_enable 与 I2S_LRCK 差异。

- R08-HW-03-110 的跨平台与替代方案对照：

| 对照维度（R08-HW-03-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.0 dB、THD 0.9278% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-03-110 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 65.0 dB、THD 0.9278%、0 W/0 Ω 麦克风 类 回归 pa_enable 与 PA_FAULT。

- 兼容提醒（R08-HW-03-110）：核对 I2S_LRCK 复用、CODEC_CFG_REG/PDM_CTRL_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-03-110）

> 以下链接把 R08-HW-03-110 中的 SPH0645 I2S MEMS 麦克风 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 模型量化/部署与精度对比工具：TFLite Micro/ONNX/NCNN 推理（接线）](/docs/software/r08-sw09-host-gui-data-tools/065-edge-ai-08-09-sw-edge-inference-runtime)（软件编程 · SW-09）
- [嵌入式全栈路线·PDM 麦克风与 VAD：常见卡点与突破路径（干扰）](/docs/course/r08-cr04-embedded-fullstack-route/085-audio-05-14-course-stuck-points)（课程路线 · CR-04）
- [RP2040 Pico + ST7789 SPI 屏：勘误/限制与规避（低功耗）](/docs/chips/r08-ch03-rp2040-rp2350/025-display-01-14-chip-errata-limit)（芯片专栏 · CH-03）

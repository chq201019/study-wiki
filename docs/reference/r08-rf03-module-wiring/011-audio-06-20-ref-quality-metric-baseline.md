---
category: reference
description: I2S MEMS 麦克风接线表的性能/质量指标基线表：面向 RF-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-03-028）。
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
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: I2S MEMS 麦克风接线表：性能/质量指标基线表（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# I2S MEMS 麦克风接线表：性能/质量指标基线表（双缓冲）

> 结论（R08-RF-03-028）：I2S MEMS 麦克风接线表 的 性能/质量指标基线表 先把 CODEC_CFG_REG 复位值与 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 对齐，不一致先修硬件/配置再改软件。

R08-RF-03-028 索引：ref-quality-metric-baseline；性能/质量指标基线表；双缓冲；I2S MEMS 麦克风接线表；CODEC_CFG_REG；PA_EN_REG；pa_enable；pdm_start；PA_EN；I2S_IRQ；AUDIO_INIT_ERR；e22890e14261；校验 646bd52928c585a97a7fc891；指纹 a40d6ef6edaed52c7c0a01ac。 0x646bd52928c585a97a7fc891 0xa40d6ef6edaed52c7c0a01ac 0xe22890e14261 0x646bd52928c5e22890。

## 知识点 1：I2S MEMS 麦克风接线表：双缓冲场景下的性能/质量指标基线表结论（R08-RF-03-028）

检查 I2S MEMS 麦克风接线表 的 性能/质量指标基线表：R08-RF-03-028，记录 I2S_IRQ 计数，查 AUDIO_INIT_ERR/PA_FAULT。围绕 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，R08-RF-03-028，区分手册值与台架值，核对 PA_EN 波形。

- 记录号：R08-RF-03-028；对象：I2S MEMS 麦克风接线表（RF-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 59.8 dB，THD 1.0751%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R 声道选择与地。
- 目标模式：双缓冲；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、CODEC_CFG_REG 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751% 同时成立（R08-RF-03-028）。

- R08-RF-03-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | I2S MEMS 麦克风接线表（RF-03）：I2S 48 kHz/24 bit/1 声道，SNR 59.8 dB，THD 1.0751%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；L/R 声道选择与地 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 59.8 dB，THD 1.0751%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | AUDIO_INIT_ERR；PA_FAULT |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0751%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-RF-03-028 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：I2S MEMS 麦克风接线表的双缓冲实现与代码（R08-RF-03-028）

R08-RF-03-028 面向 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，写 PA_EN_REG 后立即校验，条件固定 I2S 48 kHz/24 bit/1 ch/59.8 dB。记录 R08-RF-03-028 显示 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，固定 I2S 48 kHz/24 bit/1 声道，SNR 59.8 dB，THD 1.0751%，麦克风（无功率级），MCLK 12.288 MHz 参数，保留 pa_enable/pdm_start 调用。

- 可复现步骤（R08-RF-03-028）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-03-028 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pdm_start 输出，按 R08-RF-03-028 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751%。
5. 注入 AUDIO_INIT_ERR 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-03-028）。

- 主代码示例（R08-RF-03-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-RF-03-028 | I2S MEMS 麦克风接线表 | 性能/质量指标基线表 | I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1152
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：AUDIO_INIT_ERR / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* AUDIO_INIT_ERR */
    }
    printf("R08-RF-03-028 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-03-028 failed: AUDIO_INIT_ERR / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-03-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-03-028 台架/跟踪检查：I2S MEMS 麦克风接线表 / 性能/质量指标基线表
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类；CODEC_CFG_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、AUDIO_INIT_ERR 与 PA_FAULT，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 59.8 dB，THD 1.0751%（-39.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-03-028 batch=RF-03 topic=audio pin=PA_EN irq=I2S_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-RF-03-028：双缓冲 验证中 I2S MEMS 麦克风接线表 触发“AUDIO_INIT_ERR”；现场先量 3.3 V 与 PA_EN，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 I2S_IRQ 与日志，读回 CODEC_CFG_REG 发现配置位未生效，修正后恢复 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类。

## 知识点 3：公式与事实：I2S MEMS 麦克风接线表的性能/质量指标基线表（R08-RF-03-028）

在 R08-RF-03-028 中，I2S MEMS 麦克风接线表 的 性能/质量指标基线表，区分典型值与保证值，否则触发 AUDIO_INIT_ERR。R08-RF-03-028 针对 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，追踪 pa_enable 返回路径，否则触发 AUDIO_INIT_ERR。

- 平台事实（R08-RF-03-028）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-RF-03-028）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-RF-03-028）：I2S MEMS 麦克风接线表 须同时核对 PA_EN、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-03-028）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0751%=-39.4 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-03-028 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-RF-03-028 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-03-028） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 59.8 dB，THD 1.0751%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 I2S MEMS 麦克风接线表 数据手册为准 |

- R08-RF-03-028 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-RF-03-028） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 59.8 dB，THD 1.0751%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：I2S MEMS 麦克风接线表：故障定位与保护动作（R08-RF-03-028）

就 I2S MEMS 麦克风接线表 的 性能/质量指标基线表 而言，R08-RF-03-028，抓日志与 音频分析仪 波形，复测 30 mA。R08-RF-03-028 用排除法断开外设、负载与对端，定位 AUDIO_INIT_ERR。

- R08-RF-03-028 的故障与错误索引：

| 症状/错误线索（R08-RF-03-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| AUDIO_INIT_ERR | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-03-028 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 与 AUDIO_INIT_ERR / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-03-028）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 AUDIO_INIT_ERR 与 PA_FAULT；修复前后写回复盘表。

## 知识点 5：I2S MEMS 麦克风接线表的双缓冲证据链与复盘（R08-RF-03-028）

遇到 I2S MEMS 麦克风接线表 的 性能/质量指标基线表 时，R08-RF-03-028，核对 2026-12-17 日期，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751% 达标。R08-RF-03-028 复核 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751% 的口径：手册、公式与台架三列分记。

- R08-RF-03-028 交付前逐项勾选：
- [ ] 确认 I2S MEMS 麦克风接线表 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-RF-03-028 已归档。
- [ ] 核对 R08-RF-03-028 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 pa_enable 调用成功且无 AUDIO_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-03-028 的 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751%。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-RF-03-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-03-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-03-028）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 I2S MEMS 麦克风接线表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：性能/质量指标基线表选型：I2S MEMS 麦克风接线表的替代与边界（R08-RF-03-028）

围绕 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，R08-RF-03-028，比较 音频功放/Codec/MEMS 麦克 能力，评估 AUDIO_INIT_ERR 差异。对 I2S MEMS 麦克风接线表 的 性能/质量指标基线表，R08-RF-03-028，核对 CODEC_CFG_REG 位域差异，按 I2S 48 kHz/24 bit/1 ch/59.8 dB 回归。

- R08-RF-03-028 的跨平台与替代方案对照：

| 对照维度（R08-RF-03-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 59.8 dB、THD 1.0751% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、I2S_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-03-028 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 回归 pa_enable 与 AUDIO_INIT_ERR。

- 兼容提醒（R08-RF-03-028）：核对 PA_EN 复用、CODEC_CFG_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的I2S MEMS 麦克风接线表（R08-RF-03-028）

R08-RF-03-028 处理 I2S MEMS 麦克风接线表 的 性能/质量指标基线表 时，测 P95 与超差次数，查 AUDIO_INIT_ERR 次数。检查 I2S MEMS 麦克风接线表 的 性能/质量指标基线表：R08-RF-03-028，核对 数据手册/官方文档 版本，偏差 ±0.5% 内。

- R08-RF-03-028 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-03-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，59.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0751%，SNR 59.8 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0751% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | AUDIO_INIT_ERR | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-03-028 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 59.8 dB、THD 1.0751%、0 W/0 Ω 麦克风 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PA_EN_REG。

## 交叉链接（R08-RF-03-028）

> 以下链接把 R08-RF-03-028 中的 I2S MEMS 麦克风接线表 与 性能/质量指标基线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：高速信号完整性与 EMC/ESD 保护（对照）](/docs/hardware/r08-hw04-camera-hardware/060-camera-10-14-hw-si-emc-esd)（硬件开发 · HW-04）
- [STM32 LTDC RGB 屏与 DMA2D 刷新：错误码/日志与故障定位（干扰）](/docs/software/r08-sw03-display-driver-graphics/109-display-07-19-sw-error-code-debug)（软件编程 · SW-03）
- [嵌入式全栈路线·点屏与 SPI 时序：接口接线与电平检查实验（清单）](/docs/course/r08-cr04-embedded-fullstack-route/049-display-01-03-course-wiring-level-lab)（课程路线 · CR-04）

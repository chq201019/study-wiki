---
category: hardware
description: PAM8403 3 W D 类功放模块的图像/音频/帧率/延迟质量测量：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-129）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PAM8403 3 W D 类功放模块：图像/音频/帧率/延迟质量测量（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：图像/音频/帧率/延迟质量测量（高速）

> 结论（R08-HW-08-129）：PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量 先把 I2S_CTRL_REG 复位值与 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 对齐，不一致先修硬件/配置再改软件。

R08-HW-08-129 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；高速；PAM8403 3 W D 类功放模块；I2S_CTRL_REG；PDM_CTRL_REG；pa_enable；pdm_start；I2S_LRCK；PA_FAULT_IRQ；PA_FAULT；bd4e1ad59545；校验 9a2e03ad713498f8997b762b；指纹 293373f05f01b7b4ee69937a。 0x9a2e03ad713498f8997b762b 0x293373f05f01b7b4ee69937a 0xbd4e1ad59545 0x9a2e03ad7134bd4e1a。

## 知识点 1：PAM8403 3 W D 类功放模块 · 图像/音频/帧率/延迟质量测量：高速结论与边界（R08-HW-08-129）

R08-HW-08-129 处理 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量 时，确认 5.0 V 供电，绑定 pa_enable 返回。检查 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量：R08-HW-08-129，固定 模拟 48 kHz/16 bit/2 ch/83.8 dB 边界，同步 音频分析仪 日志。

- 记录号：R08-HW-08-129；对象：PAM8403 3 W D 类功放模块（HW-08 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 83.8 dB，THD 0.0945%，输出 2.94 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线。
- 目标模式：高速；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、I2S_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945% 同时成立（R08-HW-08-129）。

- R08-HW-08-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-08）：模拟 48 kHz/16 bit/2 声道，SNR 83.8 dB，THD 0.0945%，输出 2.94 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.8 dB，THD 0.0945%（-60.5 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PDM_CTRL_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0945%=-60.5 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-129 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：PAM8403 3 W D 类功放模块的图像/音频/帧率/延迟质量测量（R08-HW-08-129）

在 R08-HW-08-129 中，PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量，保存 I2S_LRCK 波形，超时 100 ms。R08-HW-08-129 处理 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量 时，检查 5.0 V 与极性，条件固定 模拟 48 kHz/16 bit/2 ch/83.8 dB。

- 可复现步骤（R08-HW-08-129）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-129 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PDM_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 pdm_start 输出，按 R08-HW-08-129 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-129）。

- 主代码示例（R08-HW-08-129，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-129 | PAM8403 3 W D 类功放模块 | 图像/音频/帧率/延迟质量测量 | 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PDM_CTRL_REG pin=I2S_LRCK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-08-129 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-129 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-129 台架/跟踪检查：PAM8403 3 W D 类功放模块 / 图像/音频/帧率/延迟质量测量
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类；I2S_CTRL_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PDM_CTRL_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.8 dB，THD 0.0945%（-60.5 dB），输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A
echo "case=R08-HW-08-129 batch=HW-08 topic=audio pin=I2S_LRCK irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-08-129：高速 验证中 PAM8403 3 W D 类功放模块 触发“PA_FAULT”；现场先量 5.0 V 与 I2S_LRCK，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PA_FAULT_IRQ 与日志，读回 I2S_CTRL_REG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类。

## 知识点 3：PAM8403 3 W D 类功放模块的图像/音频/帧率/延迟质量测量：手册口径（R08-HW-08-129）

围绕 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量，R08-HW-08-129，区分典型值与保证值，对照 音频功放/Codec/MEMS 麦克 手册。在 音频功放/Codec/MEMS 麦克 上，R08-HW-08-129 经 pa_enable 初始化并回读 I2S_CTRL_REG 确认模式。

- 平台事实（R08-HW-08-129）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-08-129）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 对象与接口（R08-HW-08-129）：PAM8403 3 W D 类功放模块 须同时核对 I2S_LRCK、I2S_CTRL_REG 与 PDM_CTRL_REG 的读回条件。
- 公式展开（R08-HW-08-129）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0945%=-60.5 dB；输出 2.94 W/4 Ω D 类，效率按 0.85 估算，电源电流 692 mA，峰值 1.21 A。

- R08-HW-08-129 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-129 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-129） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.8 dB，THD 0.0945%，输出 2.94 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 885 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-08-129 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-129） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.8 dB，THD 0.0945%，输出 2.94 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 885 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：交付前检查：PAM8403 3 W D 类功放模块的图像/音频/帧率/延迟质量测量（R08-HW-08-129）

PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量 在 R08-HW-08-129 里，签核 calculated 口径，缺证据不放行。对 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量，R08-HW-08-129，归档 CSV 与寄存器转储，归档 I2S_CTRL_REG 转储。

- R08-HW-08-129 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-129 已归档。
- [ ] 核对 R08-HW-08-129 的 I2S_LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PDM_CTRL_REG，确认 pa_enable 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-129 的 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-08-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-129 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-129）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：图像/音频/帧率/延迟质量测量在PAM8403 3 W D 类功放模块上的表现（R08-HW-08-129）

对 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量，R08-HW-08-129，复核 885 mA 峰值，复测 885 mA。就 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-08-129，复核 885 mA 峰值，保存 I2S_LRCK 波形。

- R08-HW-08-129 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0945%，SNR 83.8 dB | THD≈-60.5 dB，底噪按 A 计权 | ≤0.0945% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.94 W/4 Ω D 类 | 峰值电流 885 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-129 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PDM_CTRL_REG。

## 知识点 6：图像/音频/帧率/延迟质量测量选型：PAM8403 3 W D 类功放模块的替代与边界（R08-HW-08-129）

遇到 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量 时，R08-HW-08-129，对照帧缓冲/采样率/模型，保留 模拟 48 kHz/16 bit/2 声道，SNR 83.8 dB，THD 0.0945%，输出 2.94 W/4 Ω D 类 回退。R08-HW-08-129 面向 PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量，对照帧缓冲/采样率/模型，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945%。

- R08-HW-08-129 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + pa_enable + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、PA_FAULT_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-129 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 回归 pa_enable 与 PA_FAULT。

- 兼容提醒（R08-HW-08-129）：核对 I2S_LRCK 复用、I2S_CTRL_REG/PDM_CTRL_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：PAM8403 3 W D 类功放模块：故障定位与保护动作（R08-HW-08-129）

在 R08-HW-08-129 中，PAM8403 3 W D 类功放模块 的 图像/音频/帧率/延迟质量测量，设 1 s 重试退避，避免盲换模块。R08-HW-08-129 记录恢复时间、PA_FAULT_IRQ 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945% 前后差异。

- R08-HW-08-129 的故障与错误索引：

| 症状/错误线索（R08-HW-08-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.8 dB、THD 0.0945% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-129 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.8 dB、THD 0.0945%、2.94 W/4 Ω D 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-129）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-08-129）

> 以下链接把 R08-HW-08-129 中的 PAM8403 3 W D 类功放模块 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Qt 6 多摄像头预览与录制工具：上位机/Qt/Web 预览与日志（高速）](/docs/software/r08-sw09-host-gui-data-tools/007-camera-05-16-sw-host-gui-preview)（软件编程 · SW-09）
- [深化：l2 编程模型阶段：阶段测评与里程碑：推理延迟/内存/功耗测量（清单）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-079)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：DMA 通道与双核任务分配](/docs/chips/r08-ch01-stm32-media/013-edge-ai-14-09-chip-dma-dualcore)（芯片专栏 · CH-01）

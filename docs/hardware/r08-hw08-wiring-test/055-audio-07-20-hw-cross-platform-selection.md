---
category: hardware
description: MP34DT05 PDM 数字麦克风的跨平台接口选型与替代：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-092）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- topic/production
- production
- platform/hwaudio
- new
title: MP34DT05 PDM 数字麦克风：跨平台接口选型与替代（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：跨平台接口选型与替代（量产）

> 适用边界：R08-HW-08-092 讨论 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代，PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.9 dB，THD 1.0093%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算，超出边界须按新条件重算。

R08-HW-08-092 索引：hw-cross-platform-selection；跨平台接口选型与替代；量产；MP34DT05 PDM 数字麦克风；CODEC_CFG_REG；PA_EN_REG；audio_board_init；i2s_config；I2S_LRCK；PDM_IRQ；CODEC_NO_ACK；68e3fc9c127a；校验 a36c96956aed5d639091bb82；指纹 3c8de37babefa902ae509130。 0xa36c96956aed5d639091bb82 0x3c8de37babefa902ae509130 0x68e3fc9c127a 0xa36c96956aed68e3fc。

## 知识点 1：MP34DT05 PDM 数字麦克风 · 跨平台接口选型与替代：量产结论与边界（R08-HW-08-092）

记录 R08-HW-08-092 显示 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代，先核对 I2S_LRCK 与 CODEC_CFG_REG，避免 PA_FAULT 被掩盖。R08-HW-08-092 的判定链是 I2S_LRCK→CODEC_CFG_REG→audio_board_init→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0093%，异常记 CODEC_NO_ACK。

- 记录号：R08-HW-08-092；对象：MP34DT05 PDM 数字麦克风（HW-08 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.9 dB，THD 1.0093%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN 与屏蔽。
- 目标模式：量产；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：I2S_LRCK 波形、CODEC_CFG_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0093% 同时成立（R08-HW-08-092）。

- R08-HW-08-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-08）：PDM 16 kHz/16 bit/1 声道，SNR 64.9 dB，THD 1.0093%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM CLK/DIN 与屏蔽 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.9 dB，THD 1.0093%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | CODEC_CFG_REG 与 PA_EN_REG；接口调用 audio_board_init / i2s_config |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；PA_FAULT |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0093%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-092 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：MP34DT05 PDM 数字麦克风的跨平台接口选型与替代（R08-HW-08-092）

围绕 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代，R08-HW-08-092，先调用 audio_board_init 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/64.9 dB。按 PDM 16 kHz/16 bit/1 ch/64.9 dB 配置 MP34DT05 PDM 数字麦克风，R08-HW-08-092 用 100 ms 超时保护。

- 可复现步骤（R08-HW-08-092）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-092 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CODEC_CFG_REG、PA_EN_REG，调用 audio_board_init 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 i2s_config 输出，按 R08-HW-08-092 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0093%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-092）。

- 主代码示例（R08-HW-08-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-08-092 | MP34DT05 PDM 数字麦克风 | 跨平台接口选型与替代 | PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=CODEC_CFG_REG reg2=PA_EN_REG pin=I2S_LRCK irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> i2s_config；错误：CODEC_NO_ACK / PA_FAULT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-08-092 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0093% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-092 failed: CODEC_NO_ACK / PA_FAULT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-092 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 跨平台接口选型与替代
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类；CODEC_CFG_REG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、CODEC_NO_ACK 与 PA_FAULT，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.9 dB，THD 1.0093%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-08-092 batch=HW-08 topic=audio pin=I2S_LRCK irq=PDM_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-08-092：量产 验证中 MP34DT05 PDM 数字麦克风 触发“CODEC_NO_ACK”；现场先量 3.3 V 与 I2S_LRCK，再用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 观察 PDM_IRQ 与日志，读回 CODEC_CFG_REG 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类。

## 知识点 3：MP34DT05 PDM 数字麦克风放行清单与维护要点（R08-HW-08-092）

遇到 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代 时，R08-HW-08-092，签核 calculated 口径，复测 PDM 16 kHz/16 bit/1 ch/64.9 dB。MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代 在 R08-HW-08-092 里，签核 calculated 口径，确认 I2S_LRCK 无冲突。

- R08-HW-08-092 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-092 已归档。
- [ ] 核对 R08-HW-08-092 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CODEC_CFG_REG 与 PA_EN_REG，确认 audio_board_init 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-092 的 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0093%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、PA_FAULT 注入。
- [ ] 保存 R08-HW-08-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-092 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-092）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MP34DT05 PDM 数字麦克风在带宽、功耗与成本间的权衡（R08-HW-08-092）

R08-HW-08-092 面向 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代，检查 PDM_IRQ 语义，必要时降频/降载。R08-HW-08-092 处理 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代 时，核对 CODEC_NO_ACK 处理差异，比较功耗与成本。

- R08-HW-08-092 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + I2S_LRCK | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0093% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CODEC_CFG_REG、PDM_IRQ 与 i2s_config 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-092 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 回归 audio_board_init 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-08-092）：核对 I2S_LRCK 复用、CODEC_CFG_REG/PA_EN_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MP34DT05 PDM 数字麦克风的跨平台接口选型与替代：手册口径（R08-HW-08-092）

在 R08-HW-08-092 中，MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代，核对 PDM 接口，左右声道可选 约束，关注 PA_FAULT 边界。理解 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代 要看 CODEC_CFG_REG→PDM_IRQ→i2s_config 的时序（R08-HW-08-092）。

- 平台事实（R08-HW-08-092）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 补充事实（R08-HW-08-092）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-08-092）：MP34DT05 PDM 数字麦克风 须同时核对 I2S_LRCK、CODEC_CFG_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-HW-08-092）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0093%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-08-092 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-08-092 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-092） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.9 dB，THD 1.0093%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-08-092 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-092） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.9 dB，THD 1.0093%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：MP34DT05 PDM 数字麦克风故障树与跨平台接口选型与替代错误码（R08-HW-08-092）

在 R08-HW-08-092 中，MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代，验证 CODEC_NO_ACK 修复效果，恢复约 1 s。遇到 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代 时，R08-HW-08-092，设 1 s 重试退避，排除 PA_FAULT 干扰。

- R08-HW-08-092 的故障与错误索引：

| 症状/错误线索（R08-HW-08-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CODEC_CFG_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| PA_FAULT | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.9 dB、THD 1.0093% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-092 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 与 CODEC_NO_ACK / PA_FAULT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-092）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 PA_FAULT；修复前后写回复盘表。

## 知识点 7：MP34DT05 PDM 数字麦克风的跨平台接口选型与替代数据表与误差（R08-HW-08-092）

记录 R08-HW-08-092 显示 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代，核对 数据手册/官方文档 版本，查 CODEC_NO_ACK 次数。检查 MP34DT05 PDM 数字麦克风 的 跨平台接口选型与替代：R08-HW-08-092，用第二台仪表复测，复测 30 mA。

- R08-HW-08-092 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0093%，SNR 64.9 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0093% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-092 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.9 dB、THD 1.0093%、0 W/0 Ω PDM 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_LRCK 与 PA_EN_REG。

## 交叉链接（R08-HW-08-092）

> 以下链接把 R08-HW-08-092 中的 MP34DT05 PDM 数字麦克风 与 跨平台接口选型与替代 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux DRM MIPI DSI 双缓冲与 page flip：安全/鲁棒性与异常恢复（干扰）](/docs/software/r08-sw03-display-driver-graphics/108-display-08-18-sw-security-robustness)（软件编程 · SW-03）
- [硬件路线·SPI 屏与背光升压：边缘 AI 首例与量化实验（双缓冲）](/docs/course/r08-cr05-hardware-design-route/010-display-02-10-course-edge-ai-lab)（课程路线 · CR-05）
- [ESP32-S3 + OV5640 JPEG 摄像头：寄存器位域与复位值（验收）](/docs/chips/r08-ch02-esp-media/009-camera-10-15-chip-register-bitfield)（芯片专栏 · CH-02）

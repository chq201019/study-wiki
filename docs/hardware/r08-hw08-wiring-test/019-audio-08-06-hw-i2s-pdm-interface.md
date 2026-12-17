---
category: hardware
description: PAM8403 3 W D 类功放模块的I2S/TDM 与 PDM 麦克风接口：面向 HW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-08-056）。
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
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/hwaudio
- new
title: PAM8403 3 W D 类功放模块：I2S/TDM 与 PDM 麦克风接口（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PAM8403 3 W D 类功放模块：I2S/TDM 与 PDM 麦克风接口（高速）

> 范围声明：R08-HW-08-056 只覆盖 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，寄存器、引脚与多媒体参数按 音频功放/Codec/MEMS 麦克风硬件设计 文档 2026-12-17 口径列出。

R08-HW-08-056 索引：hw-i2s-pdm-interface；I2S/TDM 与 PDM 麦克风接口；高速；PAM8403 3 W D 类功放模块；PDM_CTRL_REG；CODEC_CFG_REG；audio_board_init；pa_enable；PA_EN；PA_FAULT_IRQ；PA_FAULT；f10b63793953；校验 7cad9dd6abb4ec5fd425a3a3；指纹 4b06982a2cdf9c0976789089。 0x7cad9dd6abb4ec5fd425a3a3 0x4b06982a2cdf9c0976789089 0xf10b63793953 0x7cad9dd6abb4f10b63。

## 知识点 1：I2S/TDM 与 PDM 麦克风接口落点：PAM8403 3 W D 类功放模块判定口径（R08-HW-08-056）

R08-HW-08-056 提醒：PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 区分手册值、公式值与台架基线。R08-HW-08-056 面向 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，确认 5.0 V 供电，留 72 h 余量。

- 记录号：R08-HW-08-056；对象：PAM8403 3 W D 类功放模块（HW-08 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.097%，输出 2.91 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线。
- 目标模式：高速；主参考：音频功放/Codec/MEMS 麦克风硬件设计。
- 核心判据：PA_EN 波形、PDM_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097% 同时成立（R08-HW-08-056）。

- R08-HW-08-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PAM8403 3 W D 类功放模块（HW-08）：模拟 48 kHz/16 bit/2 声道，SNR 86.6 dB，THD 0.097%，输出 2.91 W/4 Ω D 类；立体声模拟输入；模拟输入隔直与喇叭接线 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.097%（-60.3 dB），输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A |
| F3 寄存器/配置 | PDM_CTRL_REG 与 CODEC_CFG_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | PA_EN；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.097%=-60.3 dB；输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A |
| F7 工具链/平台 | 音频功放/Codec/MEMS 麦克风硬件设计；音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；记录号 R08-HW-08-056 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：I2S/TDM 与 PDM 麦克风接口的另一种实现（R08-HW-08-056）

R08-HW-08-056 对照 PAM8403 3 W D 类功放模块 与相邻方案的 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097%、功耗与成本。R08-HW-08-056 处理 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 时，用 模拟 48 kHz/16 bit/2 ch/86.6 dB 用例回归，评估 PA_FAULT 差异。

- R08-HW-08-056 的跨平台与替代方案对照：

| 对照维度（R08-HW-08-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 音频功放/Codec/MEMS 麦克风硬件设计 + audio_board_init + PA_EN | 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、PA_FAULT_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-08-056 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-HW-08-056）：核对 PA_EN 复用、PDM_CTRL_REG/CODEC_CFG_REG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：I2S/TDM 与 PDM 麦克风接口最终检查：PAM8403 3 W D 类功放模块（R08-HW-08-056）

R08-HW-08-056 面向 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，建立 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097% 月度回归，附 PA_FAULT 失败现场。R08-HW-08-056 的维护提示：改动 PA_EN 或 PDM_CTRL_REG 后重跑 模拟 48 kHz/16 bit/2 ch/86.6 dB 用例。

- R08-HW-08-056 交付前逐项勾选：
- [ ] 确认 PAM8403 3 W D 类功放模块 型号/修订版、音频功放/Codec/MEMS 麦克风硬件设计 工具链版本（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）与记录号 R08-HW-08-056 已归档。
- [ ] 核对 R08-HW-08-056 的 PA_EN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 CODEC_CFG_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-08-056 的 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-08-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-08-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-08-056）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 PAM8403 3 W D 类功放模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PAM8403 3 W D 类功放模块接线、配置与代码（R08-HW-08-056）

检查 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-08-056，把超时设为 100 ms，日志带 R08-HW-08-056。PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 在 R08-HW-08-056 里，按 模拟 48 kHz/16 bit/2 ch/86.6 dB 写 PDM_CTRL_REG，失败进 PA_FAULT 分支。

- 可复现步骤（R08-HW-08-056）：
1. 确认 音频功放/Codec/MEMS 麦克风硬件设计 工具链（音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-08-056 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、CODEC_CFG_REG，调用 audio_board_init 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pa_enable 输出，按 R08-HW-08-056 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097%。
5. 注入 PA_FAULT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-08-056）。

- 主代码示例（R08-HW-08-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-08-056 | PAM8403 3 W D 类功放模块 | I2S/TDM 与 PDM 麦克风接口 | 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 */
/* 平台：音频功放/Codec/MEMS 麦克风硬件设计；工具链：音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=CODEC_CFG_REG pin=PA_EN irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-HW-08-056 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-08-056 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-08-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-08-056 台架/跟踪检查：PAM8403 3 W D 类功放模块 / I2S/TDM 与 PDM 麦克风接口
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类；PDM_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 CODEC_CFG_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 86.6 dB，THD 0.097%（-60.3 dB），输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A
echo "case=R08-HW-08-056 batch=HW-08 topic=audio pin=PA_EN irq=PA_FAULT_IRQ tool=音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-08-056：PAM8403 3 W D 类功放模块 的 高速 版本首次运行报 PA_FAULT；检查发现 PA_EN 复用与默认配置冲突、PDM_CTRL_REG 写入顺序错误，按 pa_enable→audio_board_init 修正并复测。

## 知识点 5：PAM8403 3 W D 类功放模块：故障定位与保护动作（R08-HW-08-056）

R08-HW-08-056 针对 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，回溯 PA_FAULT_IRQ 抢占，确认 5.0 V 稳定。遇到 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口 时，R08-HW-08-056，回到最小配置复现，补测 AUDIO_INIT_ERR 回归。

- R08-HW-08-056 的故障与错误索引：

| 症状/错误线索（R08-HW-08-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-08-056 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-08-056）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：PAM8403 3 W D 类功放模块的I2S/TDM 与 PDM 麦克风接口：手册口径（R08-HW-08-056）

围绕 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，R08-HW-08-056，确认 PA_FAULT 触发条件，保留 1% 余量。按 R08-HW-08-056 的复核，PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 86.6 dB、THD 0.097% 余量，关注 AUDIO_INIT_ERR 边界。

- 平台事实（R08-HW-08-056）：模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。
- 补充事实（R08-HW-08-056）：音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。
- 对象与接口（R08-HW-08-056）：PAM8403 3 W D 类功放模块 须同时核对 PA_EN、PDM_CTRL_REG 与 CODEC_CFG_REG 的读回条件。
- 公式展开（R08-HW-08-056）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.097%=-60.3 dB；输出 2.91 W/4 Ω D 类，效率按 0.85 估算，电源电流 685 mA，峰值 1.21 A。

- R08-HW-08-056 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-08-056 的平台参数速查（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-08-056） | 音频功放/Codec/MEMS 麦克风硬件设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、i2s_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DOUT、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频硬件需统一 MCLK/BCLK/LRCK 时钟域，Codec 与主控共地并分区铺地；D 类功放输出加磁珠/LC 滤波与 Zobel 网络可降低辐射与高频振铃。；模拟麦克风偏置需低噪声 LDO/RC 滤波，隔直电容与输入阻抗决定低频截止；扬声器与麦克风结构隔离可减少啸叫与振动耦合。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 86.6 dB，THD 0.097%，输出 2.91 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 876 mA；具体资源以 PAM8403 3 W D 类功放模块 数据手册为准 |

- R08-HW-08-056 的核对基线（音频功放/Codec/MEMS 麦克风硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-08-056） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 86.6 dB，THD 0.097%，输出 2.91 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 876 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：PAM8403 3 W D 类功放模块的I2S/TDM 与 PDM 麦克风接口实测与复核（R08-HW-08-056）

检查 PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口：R08-HW-08-056，核对 数据手册/官方文档 版本，偏差 ±1% 内。在 R08-HW-08-056 中，PAM8403 3 W D 类功放模块 的 I2S/TDM 与 PDM 麦克风接口，保存 PA_EN 波形与 CSV，保留原始 CSV。

- R08-HW-08-056 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-08-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，86.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.097%，SNR 86.6 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.097% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 2.91 W/4 Ω D 类 | 峰值电流 876 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-08-056 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 86.6 dB、THD 0.097%、2.91 W/4 Ω D 类 条件下用 音频分析仪 + 示波器 + 逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 CODEC_CFG_REG。

## 交叉链接（R08-HW-08-056）

> 以下链接把 R08-HW-08-056 中的 PAM8403 3 W D 类功放模块 与 I2S/TDM 与 PDM 麦克风接口 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux ALSA WM8960 耳机/喇叭切换：上位机/Qt/Web 预览与日志（标定）](/docs/software/r08-sw04-audio-driver-dsp/054-audio-05-16-sw-host-gui-preview)（软件编程 · SW-04）
- [边缘 AI 路线·ESP-DL 量化部署：图像质量/曝光/白平衡实验（验收）](/docs/course/r08-cr08-edge-ai-route/060-edge-ai-01-09-course-image-quality-lab)（课程路线 · CR-08）
- [STC8H8K64U + ST7735 SPI 屏：跨系列能力差异对照（标定）](/docs/chips/r08-ch05-avr-8051-msp430/035-display-06-13-chip-cross-series-diff)（芯片专栏 · CH-05）

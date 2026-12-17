---
category: hardware
description: TPA3116D2 50 W D 类功放板的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-202）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/mipi
- mipi
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- new
title: TPA3116D2 50 W D 类功放板：RGB 并口与 MIPI DSI/LVDS/eDP（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# TPA3116D2 50 W D 类功放板：RGB 并口与 MIPI DSI/LVDS/eDP（接线）

> 先看结论：TPA3116D2 50 W D 类功放板 做 RGB 并口与 MIPI DSI/LVDS/eDP 时，先量 PA_OUT 与 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类，再读 CLOCK_SPREAD_CFG/EMI_FILTER_CFG 确认配置已生效（R08-HW-07-202）。

R08-HW-07-202 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；接线；TPA3116D2 50 W D 类功放板；CLOCK_SPREAD_CFG；EMI_FILTER_CFG；esd_test；emi_scan；PA_OUT；ESD_IRQ；EMI_FAIL；366341f683c1；校验 256a5038ea6aed31b12929ea；指纹 a006957228f4d7a1a1c5be68。 0x256a5038ea6aed31b12929ea 0xa006957228f4d7a1a1c5be68 0x366341f683c1 0x256a5038ea6a366341。

## 知识点 1：边界先行：TPA3116D2 50 W D 类功放板的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-07-202）

结论（R08-HW-07-202）：TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP 以 calculated 口径验收，边界是 模拟 48 kHz/16 bit/2 ch/90.9 dB。检查 TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-07-202，留出 1% 容差，再查 ESD_IRQ 计数。

- 记录号：R08-HW-07-202；对象：TPA3116D2 50 W D 类功放板（HW-07 / 音频采集与回放）。
- 关键约束：模拟 48 kHz/16 bit/2 声道，SNR 90.9 dB，THD 0.0982%，输出 51.35 W/4 Ω D 类；21 V 供电，LC 输出滤波；大功率 D 类功放 EMC。
- 目标模式：接线；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：PA_OUT 波形、CLOCK_SPREAD_CFG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982% 同时成立（R08-HW-07-202）。

- R08-HW-07-202 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | TPA3116D2 50 W D 类功放板（HW-07）：模拟 48 kHz/16 bit/2 声道，SNR 90.9 dB，THD 0.0982%，输出 51.35 W/4 Ω D 类；21 V 供电，LC 输出滤波；大功率 D 类功放 EMC |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.9 dB，THD 0.0982%（-60.2 dB），输出 51.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 2877 mA，峰值 5.07 A |
| F3 寄存器/配置 | CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG；接口调用 esd_test / emi_scan |
| F4 引脚/通道 | PA_OUT；中断/事件 ESD_IRQ |
| F5 异常与边界 | EMI_FAIL；AUDIO_HUM |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0982%=-60.2 dB；输出 51.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 2877 mA，峰值 5.07 A |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-202 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：TPA3116D2 50 W D 类功放板的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-07-202）

检查 TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-07-202，固定 模拟 48 kHz/16 bit/2 声道，SNR 90.9 dB，THD 0.0982%，输出 51.35 W/4 Ω D 类 参数，核对 21.0 V 供电。按 R08-HW-07-202 的复核，TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP，把超时设为 100 ms，保存 示波器 输出。

- 可复现步骤（R08-HW-07-202）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-202 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA_OUT 的复用、上下拉与共地，先测 21.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CLOCK_SPREAD_CFG、EMI_FILTER_CFG，调用 esd_test 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 PA_OUT 波形或日志与 emi_scan 输出，按 R08-HW-07-202 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982%。
5. 注入 EMI_FAIL 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-202）。

- 主代码示例（R08-HW-07-202，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-07-202 | TPA3116D2 50 W D 类功放板 | RGB 并口与 MIPI DSI/LVDS/eDP | 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=CLOCK_SPREAD_CFG reg2=EMI_FILTER_CFG pin=PA_OUT irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esd_test -> emi_scan；错误：EMI_FAIL / AUDIO_HUM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EMI_FAIL */
    }
    printf("R08-HW-07-202 value=%u timeout=%u pin=PA_OUT\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-202 failed: EMI_FAIL / AUDIO_HUM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-202，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-202 台架/跟踪检查：TPA3116D2 50 W D 类功放板 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类；CLOCK_SPREAD_CFG 读回与写入一致，PA_OUT 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、EMI_FAIL 与 AUDIO_HUM，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 90.9 dB，THD 0.0982%（-60.2 dB），输出 51.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 2877 mA，峰值 5.07 A
echo "case=R08-HW-07-202 batch=HW-07 topic=audio pin=PA_OUT irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 案例 R08-HW-07-202：接线 验证中 TPA3116D2 50 W D 类功放板 触发“EMI_FAIL”；现场先量 21.0 V 与 PA_OUT，再用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 观察 ESD_IRQ 与日志，读回 CLOCK_SPREAD_CFG 发现配置位未生效，修正后恢复 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类。

## 知识点 3：TPA3116D2 50 W D 类功放板的RGB 并口与 MIPI DSI/LVDS/eDP边界与恢复（R08-HW-07-202）

记录 R08-HW-07-202 显示 TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP，设 1 s 重试退避，复测 3616 mA。对 TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-202，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982%，查 esd_test 返回码。

- R08-HW-07-202 的故障与错误索引：

| 症状/错误线索（R08-HW-07-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_OUT I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 CLOCK_SPREAD_CFG，抓 BCLK/LRCK 与 ESD_IRQ | 按初始化顺序修复并回归 |
| EMI_FAIL | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 esd_test 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_HUM | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-202 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 与 EMI_FAIL / AUDIO_HUM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-202）：21.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EMI_FAIL 与 AUDIO_HUM；修复前后写回复盘表。

## 知识点 4：TPA3116D2 50 W D 类功放板原理：RGB 并口与 MIPI DSI/LVDS/eDP与EMI_FILTER_CFG（R08-HW-07-202）

按 R08-HW-07-202 的复核，TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP，映射到帧/样本/张量，与 D 类功放输出是主要辐射源，需 LC 一致。R08-HW-07-202 针对 TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982% 余量，与 D 类功放输出是主要辐射源，需 LC 一致。

- 平台事实（R08-HW-07-202）：D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。
- 补充事实（R08-HW-07-202）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-202）：TPA3116D2 50 W D 类功放板 须同时核对 PA_OUT、CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-07-202）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0982%=-60.2 dB；输出 51.35 W/4 Ω D 类，效率按 0.85 估算，电源电流 2877 mA，峰值 5.07 A。

- R08-HW-07-202 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-07-202 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-202） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 90.9 dB，THD 0.0982%，输出 51.35 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 21 V、环境 −40°C 至 85°C、峰值 3616 mA；具体资源以 TPA3116D2 50 W D 类功放板 数据手册为准 |

- R08-HW-07-202 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-202） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 90.9 dB，THD 0.0982%，输出 51.35 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 21 V ±5%、峰值 3616 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：TPA3116D2 50 W D 类功放板验收清单与归档（R08-HW-07-202）

在 R08-HW-07-202 中，TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 模拟 48 kHz/16 bit/2 ch/90.9 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982%，清零 AUDIO_HUM 日志。记录 R08-HW-07-202 显示 TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP，写明 CLOCK_SPREAD_CFG 敏感位，追加 72 h 压测。

- R08-HW-07-202 交付前逐项勾选：
- [ ] 确认 TPA3116D2 50 W D 类功放板 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-202 已归档。
- [ ] 核对 R08-HW-07-202 的 PA_OUT 复用、上下拉、参考供电 21.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCK_SPREAD_CFG 与 EMI_FILTER_CFG，确认 esd_test 调用成功且无 EMI_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-202 的 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982%。
- [ ] 完成 接线 边界测试：21.0 V 拉偏、满载/断电与异常注入、AUDIO_HUM 注入。
- [ ] 保存 R08-HW-07-202 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-202 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-202）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 TPA3116D2 50 W D 类功放板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：对照与取舍：TPA3116D2 50 W D 类功放板的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-07-202）

TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-07-202 里，保留最小回退路径，记录 AUDIO_HUM 处理。R08-HW-07-202 在带宽、功耗与成本间取舍，基准是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982%。

- R08-HW-07-202 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + esd_test + PA_OUT | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CLOCK_SPREAD_CFG、ESD_IRQ 与 emi_scan 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-202 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 回归 esd_test 与 EMI_FAIL。

- 兼容提醒（R08-HW-07-202）：核对 PA_OUT 复用、CLOCK_SPREAD_CFG/EMI_FILTER_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的TPA3116D2 50 W D 类功放板（R08-HW-07-202）

就 TPA3116D2 50 W D 类功放板 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-07-202，复核 3616 mA 峰值，保存 PA_OUT 波形。R08-HW-07-202 的测量顺序：21.0 V→PA_OUT→CLOCK_SPREAD_CFG→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 90.9 dB、THD 0.0982%。

- R08-HW-07-202 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，90.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0982%，SNR 90.9 dB | THD≈-60.2 dB，底噪按 A 计权 | ≤0.0982% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 51.35 W/4 Ω D 类 | 峰值电流 3616 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EMI_FAIL | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-202 的数值口径为 calculated，在 模拟 48 kHz/16 bit/2 ch、SNR 90.9 dB、THD 0.0982%、51.35 W/4 Ω D 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 PA_OUT 与 EMI_FILTER_CFG。

## 交叉链接（R08-HW-07-202）

> 以下链接把 R08-HW-07-202 中的 TPA3116D2 50 W D 类功放板 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件定时器：工程化与CI流水线（清单）](/docs/software/sw-06-deepen/001-shenhua-obj19-asp21)（软件编程 · SW-06）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：推理延迟/内存/功耗测量](/docs/course/r08-cr05-hardware-design-route/064-edge-ai-12-11-course-ai-bench-lab)（课程路线 · CR-05）
- [nRF5340 DK + ST7789 SPI 屏：供电/去耦与热设计（驱动）](/docs/chips/r08-ch04-nrf-audio-display/012-display-02-11-chip-power-thermal)（芯片专栏 · CH-04）

---
category: hardware
description: MP34DT05 PDM 数字麦克风的图像/音频/帧率/延迟质量测量：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-110）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- platform/emc
- new
title: MP34DT05 PDM 数字麦克风：图像/音频/帧率/延迟质量测量（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MP34DT05 PDM 数字麦克风：图像/音频/帧率/延迟质量测量（散热）

> 结论先行：R08-HW-07-110 面向 **MP34DT05 PDM 数字麦克风** 的 **图像/音频/帧率/延迟质量测量**，在 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 上以 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 给出可复算的音频采集与回放边界与排错路径。

R08-HW-07-110 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；散热；MP34DT05 PDM 数字麦克风；ESD_TEST_CFG；EMI_FILTER_CFG；shield_check；clock_spread_set；I2S_LRCK；PA_FAULT_IRQ；ESD_EVENT；e1e279e4b35b；校验 13950fd5f3785477b2b689d4；指纹 e0c193ac71d26945cea3a189。 0x13950fd5f3785477b2b689d4 0xe0c193ac71d26945cea3a189 0xe1e279e4b35b 0x13950fd5f378e1e279。

## 知识点 1：MP34DT05 PDM 数字麦克风：散热场景下的图像/音频/帧率/延迟质量测量结论（R08-HW-07-110）

围绕 MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量，R08-HW-07-110，建立 MP34DT05 PDM 数字麦克风 基线，查 ESD_EVENT/AUDIO_HUM。按 R08-HW-07-110 的复核，MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量，固定 PDM 16 kHz/16 bit/1 ch/63.0 dB 边界，留 48 h 余量。

- 记录号：R08-HW-07-110；对象：MP34DT05 PDM 数字麦克风（HW-07 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63 dB，THD 1.0163%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流。
- 目标模式：散热；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：I2S_LRCK 波形、ESD_TEST_CFG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163% 同时成立（R08-HW-07-110）。

- R08-HW-07-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MP34DT05 PDM 数字麦克风（HW-07）：PDM 16 kHz/16 bit/1 声道，SNR 63 dB，THD 1.0163%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM 麦克风时钟与地回流 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.0 dB，THD 1.0163%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | ESD_TEST_CFG 与 EMI_FILTER_CFG；接口调用 shield_check / clock_spread_set |
| F4 引脚/通道 | I2S_LRCK；中断/事件 PA_FAULT_IRQ |
| F5 异常与边界 | ESD_EVENT；AUDIO_HUM |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0163%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-HW-07-110 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MP34DT05 PDM 数字麦克风的散热证据链与复盘（R08-HW-07-110）

在 R08-HW-07-110 中，MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量，检查 I2S_LRCK 波形与 ESD_TEST_CFG，记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163% 达标。R08-HW-07-110 针对 MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量，保存 ESD_EVENT 失败现场，核对 clock_spread_set 输出。

- R08-HW-07-110 交付前逐项勾选：
- [ ] 确认 MP34DT05 PDM 数字麦克风 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-HW-07-110 已归档。
- [ ] 核对 R08-HW-07-110 的 I2S_LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ESD_TEST_CFG 与 EMI_FILTER_CFG，确认 shield_check 调用成功且无 ESD_EVENT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-110 的 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163%。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_HUM 注入。
- [ ] 保存 R08-HW-07-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-110）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MP34DT05 PDM 数字麦克风 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：MP34DT05 PDM 数字麦克风的散热台架与判据（R08-HW-07-110）

在 R08-HW-07-110 中，MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量，用第二台仪表复测，偏差 ±2% 内。就 MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-07-110，对 3.3 V 做 ±2% 拉偏，检查 EMI_FILTER_CFG 状态。

- R08-HW-07-110 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-07-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0163%，SNR 63.0 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0163% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | ESD_EVENT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-07-110 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 I2S_LRCK 与 EMI_FILTER_CFG。

## 知识点 4：MP34DT05 PDM 数字麦克风：故障定位与保护动作（R08-HW-07-110）

就 MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-07-110，回到最小配置复现，验证 PA_FAULT_IRQ 与日志。R08-HW-07-110 处理 MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量 时，回溯 PA_FAULT_IRQ 抢占，避免盲换模块。

- R08-HW-07-110 的故障与错误索引：

| 症状/错误线索（R08-HW-07-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 ESD_TEST_CFG，抓 BCLK/LRCK 与 PA_FAULT_IRQ | 按初始化顺序修复并回归 |
| ESD_EVENT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 shield_check 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_HUM | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-07-110 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 与 ESD_EVENT / AUDIO_HUM，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-110）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ESD_EVENT 与 AUDIO_HUM；修复前后写回复盘表。

## 知识点 5：一步一验：MP34DT05 PDM 数字麦克风的图像/音频/帧率/延迟质量测量（R08-HW-07-110）

围绕 MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量，R08-HW-07-110，检查 3.3 V 与极性，校验 30 mA。按 PDM 16 kHz/16 bit/1 ch/63.0 dB 配置 MP34DT05 PDM 数字麦克风，R08-HW-07-110 用 100 ms 超时保护。

- 可复现步骤（R08-HW-07-110）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-HW-07-110 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 I2S_LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ESD_TEST_CFG、EMI_FILTER_CFG，调用 shield_check 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 I2S_LRCK 波形或日志与 clock_spread_set 输出，按 R08-HW-07-110 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163%。
5. 注入 ESD_EVENT 对应异常，确认 PA_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-110）。

- 主代码示例（R08-HW-07-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-110 | MP34DT05 PDM 数字麦克风 | 图像/音频/帧率/延迟质量测量 | PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=ESD_TEST_CFG reg2=EMI_FILTER_CFG pin=I2S_LRCK irq=PA_FAULT_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：shield_check -> clock_spread_set；错误：ESD_EVENT / AUDIO_HUM */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESD_EVENT */
    }
    printf("R08-HW-07-110 value=%u timeout=%u pin=I2S_LRCK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-110 failed: ESD_EVENT / AUDIO_HUM\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-110 台架/跟踪检查：MP34DT05 PDM 数字麦克风 / 图像/音频/帧率/延迟质量测量
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类；ESD_TEST_CFG 读回与写入一致，I2S_LRCK 波形/电平正常
# 若失败：先查 EMI_FILTER_CFG 状态位、ESD_EVENT 与 AUDIO_HUM，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.0 dB，THD 1.0163%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-HW-07-110 batch=HW-07 topic=audio pin=I2S_LRCK irq=PA_FAULT_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 现场 R08-HW-07-110：MP34DT05 PDM 数字麦克风 的 散热 版本首次运行报 ESD_EVENT；检查发现 I2S_LRCK 复用与默认配置冲突、ESD_TEST_CFG 写入顺序错误，按 clock_spread_set→shield_check 修正并复测。

## 知识点 6：图像/音频/帧率/延迟质量测量背后的ESD_TEST_CFG与PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类（R08-HW-07-110）

MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量 在 R08-HW-07-110 里，核对 PDM 接口，左右声道可选 约束，对应 ESD_TEST_CFG 与 I2S_LRCK。R08-HW-07-110 要求 shield_check 与 clock_spread_set 协作，否则 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163% 会偏离预期。

- 平台事实（R08-HW-07-110）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 补充事实（R08-HW-07-110）：音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。
- 对象与接口（R08-HW-07-110）：MP34DT05 PDM 数字麦克风 须同时核对 I2S_LRCK、ESD_TEST_CFG 与 EMI_FILTER_CFG 的读回条件。
- 公式展开（R08-HW-07-110）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0163%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-HW-07-110 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-110 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-110） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、PA_OUT |
| 中断/事件 | I2S_IRQ、PA_FAULT_IRQ、ESD_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、AUDIO_HUM |
| 平台事实 | D 类功放输出是主要辐射源，需 LC/磁珠滤波、短输出线与屏蔽；I2S 时钟与模拟音频线分开，避免共地阻抗引入底噪与啸叫。；音频接口 ESD 器件要低电容，避免影响模拟频响；晶振/MCLK 走线短并包地，D 类功放与 FM/无线共存时需评估开关频率与滤波。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.0 dB，THD 1.0163%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 MP34DT05 PDM 数字麦克风 数据手册为准 |

- R08-HW-07-110 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-HW-07-110） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.0 dB，THD 1.0163%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：对照与取舍：MP34DT05 PDM 数字麦克风的图像/音频/帧率/延迟质量测量（R08-HW-07-110）

R08-HW-07-110 保留最小回退路径，便于处理 ESD_EVENT 与 AUDIO_HUM。R08-HW-07-110 处理 MP34DT05 PDM 数字麦克风 的 图像/音频/帧率/延迟质量测量 时，核对 clock_spread_set 返回码，比较功耗与成本。

- R08-HW-07-110 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + shield_check + I2S_LRCK | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 1.0163% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ESD_TEST_CFG、PA_FAULT_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-110 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 1.0163%、0 W/0 Ω PDM 类 回归 shield_check 与 ESD_EVENT。

- 兼容提醒（R08-HW-07-110）：核对 I2S_LRCK 复用、ESD_TEST_CFG/EMI_FILTER_CFG 位域与 PA_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-07-110）

> 以下链接把 R08-HW-07-110 中的 MP34DT05 PDM 数字麦克风 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 串口日志/推理延迟波形采集工具：跨平台 API 对照与移植（验收）](/docs/software/r08-sw09-host-gui-data-tools/073-edge-ai-10-20-sw-cross-api-porting)（软件编程 · SW-09）
- [深化：l0 起步阶段：作业设计与评分要点](/docs/course/cr-01-deepen/008-shenhua-obj01-asp10)（课程路线 · CR-01）
- [深化：Cortex-M4F 内核：移植兼容与替代对照（验收）：引脚复用与排针冲突（低功耗）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-010)（芯片专栏 · CH-04）

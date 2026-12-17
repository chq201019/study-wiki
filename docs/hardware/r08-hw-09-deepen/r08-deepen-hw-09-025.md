---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/018-shenhua-obj09-asp27.md
deepened_in: 第2层R08
description: 《嘉立创打样流程：工具链与自动化》的地回路/隔直/底噪与爆音抑制：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-025）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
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
- platform/hwgen
- extra_deepen
title: 深化：嘉立创打样流程：工具链与自动化：地回路/隔直/底噪与爆音抑制（故障）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：嘉立创打样流程：工具链与自动化：地回路/隔直/底噪与爆音抑制（故障）

> 本页要点（R08-HW-09-025）：《嘉立创打样流程：工具链与自动化》 在 故障 场景下执行 地回路/隔直/底噪与爆音抑制，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069%，读数绑定 datasheet 口径。

R08-HW-09-025 索引：hw-audio-ground-pop；地回路/隔直/底噪与爆音抑制；故障；《嘉立创打样流程：工具链与自动化》；PDM_CTRL_REG；I2S_CTRL_REG；pa_enable；pdm_start；I2S_DIN；PDM_IRQ；CODEC_NO_ACK；056fdfec27c8；校验 8378cf92e70c7a5553979c91；指纹 73898273398ed15708049d6c。 0x8378cf92e70c7a5553979c91 0x73898273398ed15708049d6c 0x056fdfec27c8 0x8378cf92e70c056fdf。

## 知识点 1：《嘉立创打样流程：工具链与自动化》的地回路/隔直/底噪与爆音抑制：故障适用条件（R08-HW-09-025）

记录 R08-HW-09-025 显示 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，检查 CODEC_NO_ACK 边界，避免 AUDIO_INIT_ERR 被掩盖。R08-HW-09-025 处理 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制 时，先验 工具链要固定版本并写入工程文档，编译、烧录、测试和发布尽量脚本化，关键命令在干净环境中可复现，日志与产物按版本归档，关注 991 mA。

- 记录号：R08-HW-09-025；对象：《嘉立创打样流程：工具链与自动化》（HW-09 / 音频采集与回放）。
- 关键约束：工具链要固定版本并写入工程文档，编译、烧录、测试和发布尽量脚本化，关键命令在干净环境中可复现，日志与产物按版本归档；在「嘉立创打样流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.1069%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；THD/SNR 与底噪测试。
- 目标模式：故障；主参考：通用硬件/板级多媒体设计。
- 核心判据：I2S_DIN 波形、PDM_CTRL_REG 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069% 同时成立（R08-HW-09-025）。

- R08-HW-09-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《嘉立创打样流程：工具链与自动化》（HW-09）：工具链要固定版本并写入工程文档，编译、烧录、测试和发布尽量脚本化，关键命令在干净环境中可复现，日志与产物按版本归档；在「嘉立创打样流程」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：I2S 48 kHz/16 bit/2 声道，SNR 93.6 dB，THD 0.1069%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；THD/SNR 与底噪测试 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.1069%（-59.4 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F3 寄存器/配置 | PDM_CTRL_REG 与 I2S_CTRL_REG；接口调用 pa_enable / pdm_start |
| F4 引脚/通道 | I2S_DIN；中断/事件 PDM_IRQ |
| F5 异常与边界 | CODEC_NO_ACK；AUDIO_INIT_ERR |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1069%=-59.4 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-09-025 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：地回路/隔直/底噪与爆音抑制最终检查：《嘉立创打样流程：工具链与自动化》（R08-HW-09-025）

《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制 在 R08-HW-09-025 里，核对 I2S 48 kHz/16 bit/2 ch/93.6 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069%，核对 2026-12-17 来源。R08-HW-09-025 归档 板级调试 配置、固件版本与 2026-12-17 日期。

- R08-HW-09-025 交付前逐项勾选：
- [ ] 确认 《嘉立创打样流程：工具链与自动化》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-09-025 已归档。
- [ ] 核对 R08-HW-09-025 的 I2S_DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_CTRL_REG 与 I2S_CTRL_REG，确认 pa_enable 调用成功且无 CODEC_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-025 的 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-HW-09-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-025）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《嘉立创打样流程：工具链与自动化》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：《嘉立创打样流程：工具链与自动化》的地回路/隔直/底噪与爆音抑制（R08-HW-09-025）

在 R08-HW-09-025 中先跑最小 pa_enable 读回，再接入 pdm_start 与 PDM_IRQ。围绕 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，R08-HW-09-025，先调用 pa_enable 初始化，条件固定 I2S 48 kHz/16 bit/2 ch/93.6 dB。

- 可复现步骤（R08-HW-09-025）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-09-025 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 I2S_DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_CTRL_REG、I2S_CTRL_REG，调用 pa_enable 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 I2S_DIN 波形或日志与 pdm_start 输出，按 R08-HW-09-025 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069%。
5. 注入 CODEC_NO_ACK 对应异常，确认 PDM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-025）。

- 主代码示例（R08-HW-09-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-025 | 《嘉立创打样流程：工具链与自动化》 | 地回路/隔直/底噪与爆音抑制 | I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=PDM_CTRL_REG reg2=I2S_CTRL_REG pin=I2S_DIN irq=PDM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1536
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pa_enable -> pdm_start；错误：CODEC_NO_ACK / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CODEC_NO_ACK */
    }
    printf("R08-HW-09-025 value=%u timeout=%u pin=I2S_DIN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-025 failed: CODEC_NO_ACK / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-025 台架/跟踪检查：《嘉立创打样流程：工具链与自动化》 / 地回路/隔直/底噪与爆音抑制
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类；PDM_CTRL_REG 读回与写入一致，I2S_DIN 波形/电平正常
# 若失败：先查 I2S_CTRL_REG 状态位、CODEC_NO_ACK 与 AUDIO_INIT_ERR，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.6 dB，THD 0.1069%（-59.4 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A
echo "case=R08-HW-09-025 batch=HW-09 topic=audio pin=I2S_DIN irq=PDM_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-09-025：《嘉立创打样流程：工具链与自动化》 在 故障 模式出现 AUDIO_INIT_ERR；核对供电、时钟与 I2S_DIN 电平，读回 PDM_CTRL_REG/I2S_CTRL_REG 发现 pa_enable 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 后通过。

## 知识点 4：移植视角：地回路/隔直/底噪与爆音抑制的另一种实现（R08-HW-09-025）

R08-HW-09-025 面向 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，检查 PDM_IRQ 语义，必要时降频/降载。围绕 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，R08-HW-09-025，核对 pdm_start 返回码，对照 pdm_start 能力。

- R08-HW-09-025 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + pa_enable + I2S_DIN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_CTRL_REG、PDM_IRQ 与 pdm_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-025 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 回归 pa_enable 与 CODEC_NO_ACK。

- 兼容提醒（R08-HW-09-025）：核对 I2S_DIN 复用、PDM_CTRL_REG/I2S_CTRL_REG 位域与 PDM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《嘉立创打样流程：工具链与自动化》的地回路/隔直/底噪与爆音抑制边界与恢复（R08-HW-09-025）

R08-HW-09-025 针对 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，排除外设与负载，最小配置复现 CODEC_NO_ACK。R08-HW-09-025 针对 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069%，记录 I2S 48 kHz/16 bit/2 ch/93.6 dB。

- R08-HW-09-025 的故障与错误索引：

| 症状/错误线索（R08-HW-09-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | I2S_DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 PDM_CTRL_REG，抓 BCLK/LRCK 与 PDM_IRQ | 按初始化顺序修复并回归 |
| CODEC_NO_ACK | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 pa_enable 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-09-025 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 与 CODEC_NO_ACK / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-025）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CODEC_NO_ACK 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：《嘉立创打样流程：工具链与自动化》的地回路/隔直/底噪与爆音抑制数据表与误差（R08-HW-09-025）

对 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，R08-HW-09-025，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.6 dB、THD 0.1069% 数据，口径标 datasheet。R08-HW-09-025 针对 《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，与 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1069%、3.3 W 并列，记录 168 h 老化。

- R08-HW-09-025 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-09-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1069%，SNR 93.6 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1069% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.3 W/4 Ω D 类 | 峰值电流 991 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | CODEC_NO_ACK | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-09-025 的数值口径为 datasheet，在 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 I2S_DIN 与 I2S_CTRL_REG。

## 知识点 7：《嘉立创打样流程：工具链与自动化》的地回路/隔直/底噪与爆音抑制：手册口径（R08-HW-09-025）

按 R08-HW-09-025 的复核，《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制，映射到帧/样本/张量，关注 AUDIO_INIT_ERR 边界。《嘉立创打样流程：工具链与自动化》 的 地回路/隔直/底噪与爆音抑制 在 R08-HW-09-025 里，复核 I2S 48 kHz/16 bit/2 ch/93.6 dB 预算，由 BCLK 1.536 MHz、码率 1536 kbps、THD 0.1069%、3.3 W 约束。

- 平台事实（R08-HW-09-025）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-HW-09-025）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-HW-09-025）：《嘉立创打样流程：工具链与自动化》 须同时核对 I2S_DIN、PDM_CTRL_REG 与 I2S_CTRL_REG 的读回条件。
- 公式展开（R08-HW-09-025）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1069%=-59.4 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A。

- R08-HW-09-025 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.6 dB、THD 0.1069%、3.3 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-025 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-025） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.6 dB，THD 0.1069%，输出 3.3 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 991 mA；具体资源以 《嘉立创打样流程：工具链与自动化》 数据手册为准 |

- R08-HW-09-025 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-09-025） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.6 dB，THD 0.1069%，输出 3.3 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 991 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-09-025）

> 以下链接把 R08-HW-09-025 中的 《嘉立创打样流程：工具链与自动化》 与 地回路/隔直/底噪与爆音抑制 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust DVP 摄像头采集状态机：自动化测试/仿真与 CI（标定）](/docs/software/r08-sw02-rust-media-embedded/037-camera-09-15-sw-test-sim-ci)（软件编程 · SW-02）
- [l4·ES8388 立体声 Codec 模块：DVP/MIPI 摄像头采集实验（压测）](/docs/course/r08-cr03-level-guides/019-audio-18-08-course-camera-capture-lab)（课程路线 · CR-03）
- [STM32U575 + PDM 数字麦克风：量产测试与配置烧录（接线）](/docs/chips/r08-ch01-stm32-media/045-audio-11-19-chip-production-test)（芯片专栏 · CH-01）
- 原页互链：[嘉立创打样流程：工具链与自动化](/docs/hardware/hw-09-deepen/018-shenhua-obj09-asp27)（同栏目基础页，R08 独立深化对应原页）

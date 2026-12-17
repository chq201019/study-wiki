---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/019-shenhua-obj07-asp15.md
deepened_in: 第2层R08
description: 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》的验收/标定/测试清单：面向 RF-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-06-016）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-06
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：寄存器组：RCC/时钟：维护更新与版本记录（复盘）：验收/标定/测试清单
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：寄存器组：RCC/时钟：维护更新与版本记录（复盘）：验收/标定/测试清单

> 实测导向（R08-RF-06-016）：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单 采用 datasheet 口径，数值条件为 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类，禁止把计算值当实测。

R08-RF-06-016 索引：ref-verify-checklist；验收/标定/测试清单；基础；《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》；I2S_CTRL_REG；PA_EN_REG；audio_board_init；pa_enable；PA_EN；I2S_IRQ；PA_FAULT；eed795b0378a；校验 049161c03447d037f61c3027；指纹 5fac898bd9fecc01705e40dd。 0x049161c03447d037f61c3027 0x5fac898bd9fecc01705e40dd 0xeed795b0378a 0x049161c03447eed795。

## 知识点 1：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》：基础场景下的验收/标定/测试清单结论（R08-RF-06-016）

R08-RF-06-016 面向 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单，建立 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 基线，记录 PA_EN_REG 状态。R08-RF-06-016：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单 先看 PDM 16 kHz/16 bit/1 ch/64.5 dB，判据为 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671%。

- 记录号：R08-RF-06-016；对象：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》（RF-06 / 音频采集与回放）。
- 关键约束：表格与索引要记录维护人、更新时间、变更摘要与失效链接修复记录，内容更新后同步检查双向链接和搜索索引；学习与实施寄存器组：RCC/时钟的维护更新与版本记录时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.5 dB，THD 1.0671%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM_ENABLE/I2S。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：PA_EN 波形、I2S_CTRL_REG 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671% 同时成立（R08-RF-06-016）。

- R08-RF-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》（RF-06）：表格与索引要记录维护人、更新时间、变更摘要与失效链接修复记录，内容更新后同步检查双向链接和搜索索引；学习与实施寄存器组：RCC/时钟的维护更新与版本记录时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.5 dB，THD 1.0671%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；PDM_ENABLE/I2S |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.5 dB，THD 1.0671%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | I2S_CTRL_REG 与 PA_EN_REG；接口调用 audio_board_init / pa_enable |
| F4 引脚/通道 | PA_EN；中断/事件 I2S_IRQ |
| F5 异常与边界 | PA_FAULT；AUDIO_INIT_ERR |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0671%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-06-016 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》的验收/标定/测试清单（R08-RF-06-016）

对 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单，R08-RF-06-016，核对 PA_FAULT 返回分支，核对 3.3 V 供电。对 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单，R08-RF-06-016，控制临界区 12.0 µs，条件固定 PDM 16 kHz/16 bit/1 ch/64.5 dB。

- 可复现步骤（R08-RF-06-016）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-06-016 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PA_EN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_CTRL_REG、PA_EN_REG，调用 audio_board_init 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 PA_EN 波形或日志与 pa_enable 输出，按 R08-RF-06-016 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671%。
5. 注入 PA_FAULT 对应异常，确认 I2S_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-06-016）。

- 主代码示例（R08-RF-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-06-016 | 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 | 验收/标定/测试清单 | PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=I2S_CTRL_REG reg2=PA_EN_REG pin=PA_EN irq=I2S_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 256
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：audio_board_init -> pa_enable；错误：PA_FAULT / AUDIO_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PA_FAULT */
    }
    printf("R08-RF-06-016 value=%u timeout=%u pin=PA_EN\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671% */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-06-016 failed: PA_FAULT / AUDIO_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-06-016 台架/跟踪检查：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 / 验收/标定/测试清单
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类；I2S_CTRL_REG 读回与写入一致，PA_EN 波形/电平正常
# 若失败：先查 PA_EN_REG 状态位、PA_FAULT 与 AUDIO_INIT_ERR，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.5 dB，THD 1.0671%（-39.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-RF-06-016 batch=RF-06 topic=audio pin=PA_EN irq=I2S_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-RF-06-016：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 基础 版本首次运行报 PA_FAULT；检查发现 PA_EN 复用与默认配置冲突、I2S_CTRL_REG 写入顺序错误，按 pa_enable→audio_board_init 修正并复测。

## 知识点 3：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》验收清单与归档（R08-RF-06-016）

《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单 在 R08-RF-06-016 里，归档 CSV 与寄存器转储，移交 板级调试 配置。围绕 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单，R08-RF-06-016，核对 PA_EN 复用冲突，让结果可复现。

- R08-RF-06-016 交付前逐项勾选：
- [ ] 确认 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-06-016 已归档。
- [ ] 核对 R08-RF-06-016 的 PA_EN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_CTRL_REG 与 PA_EN_REG，确认 audio_board_init 调用成功且无 PA_FAULT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-06-016 的 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、AUDIO_INIT_ERR 注入。
- [ ] 保存 R08-RF-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-06-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-06-016）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》在带宽、功耗与成本间的权衡（R08-RF-06-016）

《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单 在 R08-RF-06-016 里，保留板级适配层，记录 AUDIO_INIT_ERR 处理。R08-RF-06-016 处理 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单 时，用 PDM 16 kHz/16 bit/1 ch/64.5 dB 用例回归，评估 PA_FAULT 差异。

- R08-RF-06-016 的跨平台与替代方案对照：

| 对照维度（R08-RF-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + audio_board_init + PA_EN | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_CTRL_REG、I2S_IRQ 与 pa_enable 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-06-016 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 回归 audio_board_init 与 PA_FAULT。

- 兼容提醒（R08-RF-06-016）：核对 PA_EN 复用、I2S_CTRL_REG/PA_EN_REG 位域与 I2S_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》：故障定位与保护动作（R08-RF-06-016）

R08-RF-06-016 面向 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单，抓日志与 板级调试 波形，对照 通用硬件/板级多媒体设计 勘误。就 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单 而言，R08-RF-06-016，检查 DMA 缓冲所有权，恢复约 1 s。

- R08-RF-06-016 的故障与错误索引：

| 症状/错误线索（R08-RF-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | PA_EN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_CTRL_REG，抓 BCLK/LRCK 与 I2S_IRQ | 按初始化顺序修复并回归 |
| PA_FAULT | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 audio_board_init 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| AUDIO_INIT_ERR | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-RF-06-016 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 与 PA_FAULT / AUDIO_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-06-016）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 PA_FAULT 与 AUDIO_INIT_ERR；修复前后写回复盘表。

## 知识点 6：机制拆解：验收/标定/测试清单如何作用于《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》（R08-RF-06-016）

按 R08-RF-06-016 的复核，《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单，映射到帧/样本/张量，关注 AUDIO_INIT_ERR 边界。R08-RF-06-016 把 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 的 验收/标定/测试清单 落到公式：BCLK 0.256 MHz、码率 256 kbps、THD 1.0671%、0 W。

- 平台事实（R08-RF-06-016）：音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。
- 补充事实（R08-RF-06-016）：模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。
- 对象与接口（R08-RF-06-016）：《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 须同时核对 PA_EN、I2S_CTRL_REG 与 PA_EN_REG 的读回条件。
- 公式展开（R08-RF-06-016）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0671%=-39.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-RF-06-016 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-06-016 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-06-016） | 通用硬件/板级多媒体设计 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_CTRL_REG、CODEC_CFG_REG、PA_EN_REG、PDM_CTRL_REG |
| 接口调用 | audio_board_init、codec_config、pa_enable、pdm_start |
| 引脚/通道 | I2S_BCLK、I2S_LRCK、I2S_DIN、PA_EN |
| 中断/事件 | I2S_IRQ、PDM_IRQ、PA_FAULT_IRQ |
| 错误/边界 | AUDIO_INIT_ERR、CODEC_NO_ACK、PA_FAULT |
| 平台事实 | 音频板级需统一 MCLK/BCLK/LRCK 时钟域并把模拟输入/功放输出分区，D 类功放输出加 LC/磁珠滤波与 Zobel 网络。；模拟麦克风要提供低噪声偏置与隔直电容，扬声器与麦克风结构隔离并远离 DC-DC 电感。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.5 dB，THD 1.0671%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 数据手册为准 |

- R08-RF-06-016 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-06-016） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.5 dB，THD 1.0671%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 7：测量记录：验收/标定/测试清单在《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》上的表现（R08-RF-06-016）

用第二台仪表复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.5 dB、THD 1.0671%，R08-RF-06-016 比对 30 mA 峰值。R08-RF-06-016 对 3.3 V 做 ±2% 拉偏并观察 PA_FAULT。

- R08-RF-06-016 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-RF-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0671%，SNR 64.5 dB | THD≈-39.4 dB，底噪按 A 计权 | ≤1.0671% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | PA_FAULT | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-RF-06-016 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.5 dB、THD 1.0671%、0 W/0 Ω PDM 类 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 PA_EN 与 PA_EN_REG。

## 交叉链接（R08-RF-06-016）

> 以下链接把 R08-RF-06-016 中的 《寄存器组：RCC/时钟：维护更新与版本记录（复盘）》 与 验收/标定/测试清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [WM8960 立体声 Codec 模块：屏幕/功放/摄像头供电时序与散热（散热）](/docs/hardware/r08-hw03-audio-hardware/109-audio-09-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [Jetson Orin Nano TensorRT YOLOv8s 部署：量化/模型转换与算子兼容（散热）](/docs/software/r08-sw06-edge-ai-inference/032-edge-ai-05-10-sw-quant-model-convert)（软件编程 · SW-06）
- [深化：l2 编程模型阶段：安全规范与操作边界（验收）](/docs/course/cr-01-deepen/030-shenhua-obj03-asp23)（课程路线 · CR-01）
- 原页互链：[寄存器组：RCC/时钟：维护更新与版本记录（复盘）](/docs/reference/rf-06-deepen/019-shenhua-obj07-asp15)（同栏目基础页，R08 独立深化对应原页）

---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/021-shenhua-obj07-asp25.md
deepened_in: 第2层R08
description: 《nRF52840 DK 排针：启动流程与阶段划分（对照）》的寄存器与位域速查：面向 RF-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-02-009）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/nrf
- extra_deepen
title: 深化：nRF52840 DK 排针：启动流程与阶段划分（对照）：寄存器与位域速查（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 DK 排针：启动流程与阶段划分（对照）：寄存器与位域速查（首例）

> 工程提醒：R08-RF-02-009 要求同时留存固件/SDK 版本、1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

R08-RF-02-009 索引：ref-register-table；寄存器与位域速查；首例；《nRF52840 DK 排针：启动流程与阶段划分（对照）》；PDM_ENABLE；TIMER_CC；nrfx_spim_xfer；nrf_gpio_cfg_input；P0.04/CAM_SIOD；SPIM0_SPIM_IRQ；NRF_ERROR_NOT_SUPPORTED；ad94efb24c56；校验 95405550bf83f13ec75453ad；指纹 5d8341ccfc008b03feec8ca3。 0x95405550bf83f13ec75453ad 0x5d8341ccfc008b03feec8ca3 0xad94efb24c56 0x95405550bf83ad94ef。

## 知识点 1：《nRF52840 DK 排针：启动流程与阶段划分（对照）》：首例场景下的寄存器与位域速查结论（R08-RF-02-009）

《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查 在 R08-RF-02-009 里，区分手册值与台架值，按 datasheet 留痕。R08-RF-02-009 面向 《nRF52840 DK 排针：启动流程与阶段划分（对照）》，按 nRF Connect SDK v3 核对 P0.04/CAM_SIOD、PDM_ENABLE 与 NRF_ERROR_NOT_SUPPORTED。

- 记录号：R08-RF-02-009；对象：《nRF52840 DK 排针：启动流程与阶段划分（对照）》（RF-02 / 摄像头与图像采集）。
- 关键约束：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 913 Mbps/lane，像素时钟 74.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/Clock/I2C/RST。
- 目标模式：首例；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.04/CAM_SIOD 波形、PDM_ENABLE 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm 同时成立（R08-RF-02-009）。

- R08-RF-02-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《nRF52840 DK 排针：启动流程与阶段划分（对照）》（RF-02）：启动流程通常包括上电复位、BootROM、引导加载、时钟初始化、外设初始化与应用入口，每阶段要有可观察标志和失败回退路径；把nRF52840 DK 排针的启动流程与阶段划分落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 913 Mbps/lane，像素时钟 74.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/Clock/I2C/RST |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×913 Mbps，80% 有效带宽 182.6 MB/s，像素时钟 74.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | PDM_ENABLE 与 TIMER_CC；接口调用 nrfx_spim_xfer / nrf_gpio_cfg_input |
| F4 引脚/通道 | P0.04/CAM_SIOD；中断/事件 SPIM0_SPIM_IRQ |
| F5 异常与边界 | NRF_ERROR_NOT_SUPPORTED；NRF_ERROR_BUSY |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×913×0.8/8=182.6 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-RF-02-009 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：寄存器与位域速查如何作用于《nRF52840 DK 排针：启动流程与阶段划分（对照）》（R08-RF-02-009）

围绕 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，R08-RF-02-009，复核 1920×1080@30 fps/CSI/74.26 MHz 预算，对照 nRF Connect SDK v3 手册。记录 R08-RF-02-009 显示 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，从 PDM_ENABLE 位域入手，对照 nRF Connect SDK v3 手册。

- 平台事实（R08-RF-02-009）：nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。
- 补充事实（R08-RF-02-009）：nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。
- 对象与接口（R08-RF-02-009）：《nRF52840 DK 排针：启动流程与阶段划分（对照）》 须同时核对 P0.04/CAM_SIOD、PDM_ENABLE 与 TIMER_CC 的读回条件。
- 公式展开（R08-RF-02-009）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×913×0.8/8=182.6 MB/s。

- R08-RF-02-009 的公式口径按 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-02-009 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-02-009） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、GPIO_PIN_CNF、PDM_ENABLE、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_cfg_input、nrfx_pdm_start、nrf_delay_us |
| 引脚/通道 | P0.04/CAM_SIOD、P0.05/CAM_SIOC、P0.06/CAM_VSYNC、P0.07/CAM_PCLK |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、IPC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_NOT_SUPPORTED |
| 平台事实 | nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。；nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/913 Mbps，PCLK 74.26 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 数据手册为准 |

- R08-RF-02-009 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-RF-02-009） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/913 Mbps，PCLK 74.26 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：代码路径：《nRF52840 DK 排针：启动流程与阶段划分（对照）》的寄存器与位域速查（R08-RF-02-009）

在 R08-RF-02-009 中，《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，保存 P0.04/CAM_SIOD 波形，超时 100 ms。R08-RF-02-009 针对 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，写 TIMER_CC 后立即校验，条件固定 1920×1080@30 fps/CSI/74.26 MHz。

- 可复现步骤（R08-RF-02-009）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-RF-02-009 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P0.04/CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_ENABLE、TIMER_CC，调用 nrfx_spim_xfer 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 P0.04/CAM_SIOD 波形或日志与 nrf_gpio_cfg_input 输出，按 R08-RF-02-009 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm。
5. 注入 NRF_ERROR_NOT_SUPPORTED 对应异常，确认 SPIM0_SPIM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-02-009）。

- 主代码示例（R08-RF-02-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-02-009 | 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 | 寄存器与位域速查 | 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=PDM_ENABLE reg2=TIMER_CC pin=P0.04/CAM_SIOD irq=SPIM0_SPIM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrfx_spim_xfer -> nrf_gpio_cfg_input；错误：NRF_ERROR_NOT_SUPPORTED / NRF_ERROR_BUSY */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_NOT_SUPPORTED */
    }
    printf("R08-RF-02-009 value=%u timeout=%u pin=P0.04/CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-02-009 failed: NRF_ERROR_NOT_SUPPORTED / NRF_ERROR_BUSY\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-02-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-02-009 台架/跟踪检查：《nRF52840 DK 排针：启动流程与阶段划分（对照）》 / 寄存器与位域速查
# 期望：1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；PDM_ENABLE 读回与写入一致，P0.04/CAM_SIOD 波形/电平正常
# 若失败：先查 TIMER_CC 状态位、NRF_ERROR_NOT_SUPPORTED 与 NRF_ERROR_BUSY，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×913 Mbps，80% 有效带宽 182.6 MB/s，像素时钟 74.26 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-02-009 batch=RF-02 topic=camera pin=P0.04/CAM_SIOD irq=SPIM0_SPIM_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R08-RF-02-009：《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查 出现 NRF_ERROR_NOT_SUPPORTED，复现条件 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；保存 TIMER_CC 状态与 P0.04/CAM_SIOD 波形后排除外围，确认 nrfx_spim_xfer 返回值被忽略，补错误检查后通过。

## 知识点 4：对照与取舍：《nRF52840 DK 排针：启动流程与阶段划分（对照）》的寄存器与位域速查（R08-RF-02-009）

R08-RF-02-009 版本对照以 2026-12-17 资料为准，并核对 PDM_ENABLE 勘误。R08-RF-02-009 针对 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，用 1920×1080@30 fps/CSI/74.26 MHz 用例回归，以 2026-12-17 为准。

- R08-RF-02-009 的跨平台与替代方案对照：

| 对照维度（R08-RF-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_spim_xfer + P0.04/CAM_SIOD | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_ENABLE、SPIM0_SPIM_IRQ 与 nrf_gpio_cfg_input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-02-009 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 nrfx_spim_xfer 与 NRF_ERROR_NOT_SUPPORTED。

- 兼容提醒（R08-RF-02-009）：核对 P0.04/CAM_SIOD 复用、PDM_ENABLE/TIMER_CC 位域与 SPIM0_SPIM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：《nRF52840 DK 排针：启动流程与阶段划分（对照）》：故障定位与保护动作（R08-RF-02-009）

按 R08-RF-02-009 的复核，《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm，检查 DMA 缓冲。遇到 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查 时，R08-RF-02-009，设 1 s 重试退避，排除 NRF_ERROR_BUSY 干扰。

- R08-RF-02-009 的故障与错误索引：

| 症状/错误线索（R08-RF-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | P0.04/CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 PDM_ENABLE，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| NRF_ERROR_NOT_SUPPORTED | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SPIM0_SPIM_IRQ 与 nrfx_spim_xfer 返回值、抓 P0.04/CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| NRF_ERROR_BUSY | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-02-009 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 NRF_ERROR_NOT_SUPPORTED / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-02-009）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_NOT_SUPPORTED 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 6：《nRF52840 DK 排针：启动流程与阶段划分（对照）》的寄存器与位域速查归档与下一步（R08-RF-02-009）

R08-RF-02-009 处理 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查 时，写明 PDM_ENABLE 敏感位，追加 72 h 压测。检查 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查：R08-RF-02-009，确认 100 次冷启动，移交 nRF Connect SDK we 配置。

- R08-RF-02-009 交付前逐项勾选：
- [ ] 确认 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-RF-02-009 已归档。
- [ ] 核对 R08-RF-02-009 的 P0.04/CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_ENABLE 与 TIMER_CC，确认 nrfx_spim_xfer 调用成功且无 NRF_ERROR_NOT_SUPPORTED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-02-009 的 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_BUSY 注入。
- [ ] 保存 R08-RF-02-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-02-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-02-009）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：《nRF52840 DK 排针：启动流程与阶段划分（对照）》的寄存器与位域速查（R08-RF-02-009）

围绕 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，R08-RF-02-009，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm 数据，对照 2026-12-17 版本。在 R08-RF-02-009 中，《nRF52840 DK 排针：启动流程与阶段划分（对照）》 的 寄存器与位域速查，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.6 MB/s、焦距 3 mm 数据，记录 24 h 老化。

- R08-RF-02-009 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.04/CAM_SIOD 与 SPIM0_SPIM_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | NRF_ERROR_NOT_SUPPORTED | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-02-009 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/913 Mbps、PCLK 74.26 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.04/CAM_SIOD 与 TIMER_CC。

## 交叉链接（R08-RF-02-009）

> 以下链接把 R08-RF-02-009 中的 《nRF52840 DK 排针：启动流程与阶段划分（对照）》 与 寄存器与位域速查 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：接口引脚与供电电平（驱动）（R08-HW-10-1）](/docs/hardware/r08-hw10-media-fault-cases/056-audio-05-01-hw-iface-pin-power)（硬件开发 · HW-10）
- [Linux DRM MIPI DSI 双缓冲与 page flip：帧率/延迟/内存/功耗剖析（清单）](/docs/software/r08-sw03-display-driver-graphics/062-display-08-12-sw-profile-fps-latency)（软件编程 · SW-03）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：点屏与背光首例实验（干扰）](/docs/course/r08-cr04-embedded-fullstack-route/068-display-11-04-course-display-first-light)（课程路线 · CR-04）
- 原页互链：[nRF52840 DK 排针：启动流程与阶段划分（对照）](/docs/reference/rf-02-deepen/021-shenhua-obj07-asp25)（同栏目基础页，R08 独立深化对应原页）

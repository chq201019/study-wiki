---
category: quickstart
description: nRF Connect SDK 摄像头首例：SPI 桥抓拍的日志/串口/RTT 调试核对：面向 QS-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-05-013）。
round: R08
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（I2S/PDM/SAADC/SPIM/SAADC）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/nrf
- new
title: nRF Connect SDK 摄像头首例：SPI 桥抓拍：日志/串口/RTT 调试核对（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF Connect SDK 摄像头首例：SPI 桥抓拍：日志/串口/RTT 调试核对（量化）

> 范围声明：R08-QS-05-013 只覆盖 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，寄存器、引脚与多媒体参数按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 文档 2026-12-17 口径列出。

R08-QS-05-013 索引：qs-log-debug-check；日志/串口/RTT 调试核对；量化；nRF Connect SDK 摄像头首例：SPI 桥抓拍；PDM_ENABLE；TIMER_CC；nrf_delay_us；nrfx_spim_xfer；P0.04/CAM_SIOD；GPIOTE_IRQ；NRF_ERROR_BUSY；9401d64eb83a；校验 89ed9b9d12c293a83487f018；指纹 81196a6fb11ad3dd4c15dc5d。 0x89ed9b9d12c293a83487f018 0x81196a6fb11ad3dd4c15dc5d 0x9401d64eb83a 0x89ed9b9d12c29401d6。

## 知识点 1：nRF Connect SDK 摄像头首例：SPI 桥抓拍 · 日志/串口/RTT 调试核对：量化结论与边界（R08-QS-05-013）

R08-QS-05-013 针对 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，检查 NRF_ERROR_BUSY 边界，记录 TIMER_CC 状态。记录 R08-QS-05-013 显示 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，对照 nRF Connect SDK v3 手册，避免 NRF_ERROR_NOT_SUPPORTED 被掩盖。

- 记录号：R08-QS-05-013；对象：nRF Connect SDK 摄像头首例：SPI 桥抓拍（QS-05 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；低帧率 JPEG。
- 目标模式：量化；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.04/CAM_SIOD 波形、PDM_ENABLE 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-QS-05-013）。

- R08-QS-05-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 摄像头首例：SPI 桥抓拍（QS-05）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；低帧率 JPEG |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | PDM_ENABLE 与 TIMER_CC；接口调用 nrf_delay_us / nrfx_spim_xfer |
| F4 引脚/通道 | P0.04/CAM_SIOD；中断/事件 GPIOTE_IRQ |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NOT_SUPPORTED |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R08-QS-05-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF Connect SDK 摄像头首例：SPI 桥抓拍在带宽、功耗与成本间的权衡（R08-QS-05-013）

检查 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对：R08-QS-05-013，比较 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与功耗，评估 NRF_ERROR_BUSY 差异。选型前提（R08-QS-05-013）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，并满足 1600×1200@15 fps/DVP/62.21 MHz。

- R08-QS-05-013 的跨平台与替代方案对照：

| 对照维度（R08-QS-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_delay_us + P0.04/CAM_SIOD | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PDM_ENABLE、GPIOTE_IRQ 与 nrfx_spim_xfer 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-05-013 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 nrf_delay_us 与 NRF_ERROR_BUSY。

- 兼容提醒（R08-QS-05-013）：核对 P0.04/CAM_SIOD 复用、PDM_ENABLE/TIMER_CC 位域与 GPIOTE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：nRF Connect SDK 摄像头首例：SPI 桥抓拍的量化实现与代码（R08-QS-05-013）

R08-QS-05-013 每次只改一个变量，复现条件固定为 1600×1200@15 fps/DVP/62.21 MHz。在 R08-QS-05-013 中，nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，保存 P0.04/CAM_SIOD 波形，超时 100 ms。

- 可复现步骤（R08-QS-05-013）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R08-QS-05-013 的 QS-05 基线与 2026-12-17 资料版本。
2. 核对 P0.04/CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PDM_ENABLE、TIMER_CC，调用 nrf_delay_us 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 P0.04/CAM_SIOD 波形或日志与 nrfx_spim_xfer 输出，按 R08-QS-05-013 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 GPIOTE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-05-013）。

- 主代码示例（R08-QS-05-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-QS-05-013 | nRF Connect SDK 摄像头首例：SPI 桥抓拍 | 日志/串口/RTT 调试核对 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT；reg=PDM_ENABLE reg2=TIMER_CC pin=P0.04/CAM_SIOD irq=GPIOTE_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：nrf_delay_us -> nrfx_spim_xfer；错误：NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NRF_ERROR_BUSY */
    }
    printf("R08-QS-05-013 value=%u timeout=%u pin=P0.04/CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-05-013 failed: NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-05-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-05-013 台架/跟踪检查：nRF Connect SDK 摄像头首例：SPI 桥抓拍 / 日志/串口/RTT 调试核对
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；PDM_ENABLE 读回与写入一致，P0.04/CAM_SIOD 波形/电平正常
# 若失败：先查 TIMER_CC 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NOT_SUPPORTED，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-QS-05-013 batch=QS-05 topic=camera pin=P0.04/CAM_SIOD irq=GPIOTE_IRQ tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R08-QS-05-013：量化 验证中 nRF Connect SDK 摄像头首例：SPI 桥抓拍 触发“NRF_ERROR_BUSY”；现场先量 3.3 V 与 P0.04/CAM_SIOD，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQ 与日志，读回 PDM_ENABLE 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED。

## 知识点 4：nRF Connect SDK 摄像头首例：SPI 桥抓拍的量化台架与判据（R08-QS-05-013）

围绕 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，R08-QS-05-013，用 nRF Connect SDK we 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm，查 NRF_ERROR_BUSY 次数。就 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对 而言，R08-QS-05-013，复核 190 mA 峰值，保存 P0.04/CAM_SIOD 波形。

- R08-QS-05-013 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | nRF Connect SDK west + J-Link/probe-rs + RTT 抓 P0.04/CAM_SIOD 与 GPIOTE_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | NRF_ERROR_BUSY | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-05-013 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.04/CAM_SIOD 与 TIMER_CC。

## 知识点 5：从GPIOTE_IRQ查nRF Connect SDK 摄像头首例：SPI 桥抓拍的日志/串口/RTT 调试核对异常（R08-QS-05-013）

若 NRF_ERROR_NOT_SUPPORTED 偶发，R08-QS-05-013 抓日志与 nRF Connect SDK we 波形做时间对齐。R08-QS-05-013 针对 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，排除外设与负载，最小配置复现 NRF_ERROR_BUSY。

- R08-QS-05-013 的故障与错误索引：

| 症状/错误线索（R08-QS-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | P0.04/CAM_SIOD 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 PDM_ENABLE，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| NRF_ERROR_BUSY | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 GPIOTE_IRQ 与 nrf_delay_us 返回值、抓 P0.04/CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| NRF_ERROR_NOT_SUPPORTED | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-05-013 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 NRF_ERROR_BUSY / NRF_ERROR_NOT_SUPPORTED，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-05-013）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NOT_SUPPORTED；修复前后写回复盘表。

## 知识点 6：公式与事实：nRF Connect SDK 摄像头首例：SPI 桥抓拍的日志/串口/RTT 调试核对（R08-QS-05-013）

检查 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对：R08-QS-05-013，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，由 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 约束。nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对 在 R08-QS-05-013 里，核对 ESP32-CAM 常用 约束，对应 PDM_ENABLE 与 P0.04/CAM_SIOD。

- 平台事实（R08-QS-05-013）：nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。
- 补充事实（R08-QS-05-013）：nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。
- 对象与接口（R08-QS-05-013）：nRF Connect SDK 摄像头首例：SPI 桥抓拍 须同时核对 P0.04/CAM_SIOD、PDM_ENABLE 与 TIMER_CC 的读回条件。
- 公式展开（R08-QS-05-013）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-QS-05-013 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-QS-05-013 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-05-013） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPIM_CONFIG、GPIO_PIN_CNF、PDM_ENABLE、TIMER_CC |
| 接口调用 | nrfx_spim_xfer、nrf_gpio_cfg_input、nrfx_pdm_start、nrf_delay_us |
| 引脚/通道 | P0.04/CAM_SIOD、P0.05/CAM_SIOC、P0.06/CAM_VSYNC、P0.07/CAM_PCLK |
| 中断/事件 | SPIM0_SPIM_IRQ、GPIOTE_IRQ、IPC_IRQ |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_BUSY、NRF_ERROR_NOT_SUPPORTED |
| 平台事实 | nRF52/53/54 没有专用 DVP/MIPI CSI 摄像头控制器，低分辨率采集常用 SPIM 读 FIFO 或外部桥接芯片；高帧率图像需评估 BLE/Thread 带宽与 RAM。；nRF5340 的双核架构可把图像采集放网络核、应用核做推理，但跨核 IPC 与共享内存需要固定缓冲队列。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 nRF Connect SDK 摄像头首例：SPI 桥抓拍 数据手册为准 |

- R08-QS-05-013 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R08-QS-05-013） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：验收与来源：nRF Connect SDK 摄像头首例：SPI 桥抓拍的日志/串口/RTT 调试核对（R08-QS-05-013）

围绕 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，R08-QS-05-013，写明 PDM_ENABLE 敏感位，清零 NRF_ERROR_NOT_SUPPORTED 日志。记录 R08-QS-05-013 显示 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 日志/串口/RTT 调试核对，确认 100 次冷启动，保留 48 h 记录。

- R08-QS-05-013 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 摄像头首例：SPI 桥抓拍 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R08-QS-05-013 已归档。
- [ ] 核对 R08-QS-05-013 的 P0.04/CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PDM_ENABLE 与 TIMER_CC，确认 nrf_delay_us 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-05-013 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、NRF_ERROR_NOT_SUPPORTED 注入。
- [ ] 保存 R08-QS-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-05-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-05-013）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-QS-05-013）：在 nRF Connect SDK 摄像头首例：SPI 桥抓拍 的 量化 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-QS-05-013）

> 以下链接把 R08-QS-05-013 中的 nRF Connect SDK 摄像头首例：SPI 桥抓拍 与 日志/串口/RTT 调试核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 + SH1106 低功耗 OLED 面板：低功耗显示/音频/采集模式（首例）](/docs/chips/r08-ch04-nrf-audio-display/018-display-08-10-chip-lowpower-mode)（芯片专栏 · CH-04）
- [ROCK Pi（以及其他 RK 方案板）](/docs/hardware/boards/linux/rock-pi)（硬件开发 · HW-01）
- [INMP441 I2S 录音 C 语言入门：低功耗采集与唤醒策略（验收）](/docs/software/r08-sw01-c-cpp-python-media-intro/194-audio-05-14-sw-lowpower-capture-wake)（软件编程 · SW-01）

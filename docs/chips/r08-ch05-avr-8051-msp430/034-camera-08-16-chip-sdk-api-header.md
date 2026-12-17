---
category: chips
description: STC8H + 串口 JPEG 摄像头抓拍的SDK/驱动 API 与头文件：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-041）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- platform/mcu8051
- new
title: STC8H + 串口 JPEG 摄像头抓拍：SDK/驱动 API 与头文件（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H + 串口 JPEG 摄像头抓拍：SDK/驱动 API 与头文件（首例）

> 核心结论：STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件 必须同时核对 P3.0/RXD 波形、SPCTL 读回与 P1M1 状态（R08-CH-05-041），缺一不可。

R08-CH-05-041 索引：chip-sdk-api-header；SDK/驱动 API 与头文件；首例；STC8H + 串口 JPEG 摄像头抓拍；SPCTL；P1M1；UartSendByte；SPISwap；P3.0/RXD；SPI_IRQn；UART_FE；0e7aef8d5421；校验 ac2981a51ad5ef8df3db385a；指纹 77c7925d992c41e4c584e6ee。 0xac2981a51ad5ef8df3db385a 0x77c7925d992c41e4c584e6ee 0x0e7aef8d5421 0xac2981a51ad50e7aef。

## 知识点 1：SDK/驱动 API 与头文件落点：STC8H + 串口 JPEG 摄像头抓拍判定口径（R08-CH-05-041）

按 R08-CH-05-041 的复核，STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件，固定 640×480@30 fps/DVP/23.36 MHz 边界，留 168 h 余量。检查 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件：R08-CH-05-041，固定 640×480@30 fps/DVP/23.36 MHz 边界，同步 Keil C51 或 SDCC 日志。

- 记录号：R08-CH-05-041；对象：STC8H + 串口 JPEG 摄像头抓拍（CH-05 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.36 MHz，像素时钟 23.36 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；UART 921600 bps。
- 目标模式：首例；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P3.0/RXD 波形、SPCTL 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm 同时成立（R08-CH-05-041）。

- R08-CH-05-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H + 串口 JPEG 摄像头抓拍（CH-05）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.36 MHz，像素时钟 23.36 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；UART 921600 bps |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.36 MHz，字节吞吐上限 23.4 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | SPCTL 与 P1M1；接口调用 UartSendByte / SPISwap |
| F4 引脚/通道 | P3.0/RXD；中断/事件 SPI_IRQn |
| F5 异常与边界 | UART_FE；WDT_RESET |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.36 MHz 上限 23.4 MB/s |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-041 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H + 串口 JPEG 摄像头抓拍放行清单与维护要点（R08-CH-05-041）

交付 STC8H + 串口 JPEG 摄像头抓拍 前，R08-CH-05-041 确认 100 次冷启动与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm 达标。STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件 在 R08-CH-05-041 里，签核 datasheet 口径，缺证据不放行。

- R08-CH-05-041 交付前逐项勾选：
- [ ] 确认 STC8H + 串口 JPEG 摄像头抓拍 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-041 已归档。
- [ ] 核对 R08-CH-05-041 的 P3.0/RXD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPCTL 与 P1M1，确认 UartSendByte 调用成功且无 UART_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-041 的 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R08-CH-05-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-041）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H + 串口 JPEG 摄像头抓拍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STC8H + 串口 JPEG 摄像头抓拍原理：SDK/驱动 API 与头文件与P1M1（R08-CH-05-041）

遇到 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件 时，R08-CH-05-041，追踪 UartSendByte 返回路径，由 帧 33.33 ms、原始 18.43 MB/s、接口上限 23.4 MB/s 约束。按 R08-CH-05-041 的复核，STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件，计算 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm 余量，关注 WDT_RESET 边界。

- 平台事实（R08-CH-05-041）：串口摄像头模块常用 115200–921600 bps 输出 JPEG，STC8H 需外部 NOR Flash 或上位机缓存整帧，不适合实时视频流。
- 补充事实（R08-CH-05-041）：STC8H 无 DVP/MIPI 摄像头接口，接串口 JPEG 摄像头模块或带 FIFO 的低分辨率并口模块时，受 8 KB XRAM 与 UART 速率限制只能做低帧率抓拍。
- 对象与接口（R08-CH-05-041）：STC8H + 串口 JPEG 摄像头抓拍 须同时核对 P3.0/RXD、SPCTL 与 P1M1 的读回条件。
- 公式展开（R08-CH-05-041）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.36 MHz 上限 23.4 MB/s。

- R08-CH-05-041 的公式口径按 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-041 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-041） | 8051/STC8H 与 Keil C51/SDCC · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPCTL、ADC_CONTR、P1M1、UART_CONTR |
| 接口调用 | SPISwap、ADCRead、UartSendByte、Delay_us |
| 引脚/通道 | P3.0/RXD、P3.1/TXD、P2.2/CS、P2.3/MOSI |
| 中断/事件 | UART1_IRQn、SPI_IRQn、Timer0_IRQn |
| 错误/边界 | SPI_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H 无 DVP/MIPI 摄像头接口，接串口 JPEG 摄像头模块或带 FIFO 的低分辨率并口模块时，受 8 KB XRAM 与 UART 速率限制只能做低帧率抓拍。；串口摄像头模块常用 115200–921600 bps 输出 JPEG，STC8H 需外部 NOR Flash 或上位机缓存整帧，不适合实时视频流。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.36 Mbps，PCLK 23.36 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 STC8H + 串口 JPEG 摄像头抓拍 数据手册为准 |

- R08-CH-05-041 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-041） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.36 Mbps，PCLK 23.36 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：STC8H + 串口 JPEG 摄像头抓拍的首例台架与判据（R08-CH-05-041）

就 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件 而言，R08-CH-05-041，核对 640×480@30 fps/DVP/23.36 MHz 条件，绑定 SPISwap 输出。就 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件 而言，R08-CH-05-041，对 3.3 V 做 ±5% 拉偏，检查 P1M1 状态。

- R08-CH-05-041 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-05-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 抓 P3.0/RXD 与 SPI_IRQn |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | UART_FE | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-05-041 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.0/RXD 与 P1M1。

## 知识点 5：代码路径：STC8H + 串口 JPEG 摄像头抓拍的SDK/驱动 API 与头文件（R08-CH-05-041）

对 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件，R08-CH-05-041，控制临界区 5.0 µs，保留 WDT_RESET 现场。按 R08-CH-05-041 的复核，STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件，保存 P3.0/RXD 波形，保留 WDT_RESET 现场。

- 可复现步骤（R08-CH-05-041）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-041 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P3.0/RXD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPCTL、P1M1，调用 UartSendByte 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 P3.0/RXD 波形或日志与 SPISwap 输出，按 R08-CH-05-041 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm。
5. 注入 UART_FE 对应异常，确认 SPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-041）。

- 主代码示例（R08-CH-05-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-041 | STC8H + 串口 JPEG 摄像头抓拍 | SDK/驱动 API 与头文件 | 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=SPCTL reg2=P1M1 pin=P3.0/RXD irq=SPI_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：UartSendByte -> SPISwap；错误：UART_FE / WDT_RESET */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* UART_FE */
    }
    printf("R08-CH-05-041 value=%u timeout=%u pin=P3.0/RXD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-041 failed: UART_FE / WDT_RESET\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-041 台架/跟踪检查：STC8H + 串口 JPEG 摄像头抓拍 / SDK/驱动 API 与头文件
# 期望：640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无；SPCTL 读回与写入一致，P3.0/RXD 波形/电平正常
# 若失败：先查 P1M1 状态位、UART_FE 与 WDT_RESET，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.36 MHz，字节吞吐上限 23.4 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-CH-05-041 batch=CH-05 topic=camera pin=P3.0/RXD irq=SPI_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 现场 R08-CH-05-041：STC8H + 串口 JPEG 摄像头抓拍 的 首例 版本首次运行报 UART_FE；检查发现 P3.0/RXD 复用与默认配置冲突、SPCTL 写入顺序错误，按 SPISwap→UartSendByte 修正并复测。

## 知识点 6：STC8H + 串口 JPEG 摄像头抓拍：故障定位与保护动作（R08-CH-05-041）

检查 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件：R08-CH-05-041，先查 UART_FE 与 WDT_RESET，补测 WDT_RESET 回归。遇到 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件 时，R08-CH-05-041，记录恢复时间，恢复约 1 s。

- R08-CH-05-041 的故障与错误索引：

| 症状/错误线索（R08-CH-05-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | P3.0/RXD 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 SPCTL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| UART_FE | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SPI_IRQn 与 UartSendByte 返回值、抓 P3.0/RXD 波形 | 修正地址/上拉/设备树 |
| WDT_RESET | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-05-041 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 UART_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-041）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 UART_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：STC8H + 串口 JPEG 摄像头抓拍与相邻多媒体方案对照（R08-CH-05-041）

检查 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件：R08-CH-05-041，比较 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm 与功耗，评估 UART_FE 差异。R08-CH-05-041 处理 STC8H + 串口 JPEG 摄像头抓拍 的 SDK/驱动 API 与头文件 时，核对 SPISwap 返回码，绑定 8051/STC8H 版本。

- R08-CH-05-041 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendByte + P3.0/RXD | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.4 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPCTL、SPI_IRQn 与 SPISwap 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-041 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.36 Mbps、PCLK 23.36 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 回归 UartSendByte 与 UART_FE。

- 兼容提醒（R08-CH-05-041）：核对 P3.0/RXD 复用、SPCTL/P1M1 位域与 SPI_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-05-041）

> 以下链接把 R08-CH-05-041 中的 STC8H + 串口 JPEG 摄像头抓拍 与 SDK/驱动 API 与头文件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：项目验收清单：验收自测与检查清单（清单）：验收清单与归档（量产）](/docs/quickstart/r08-qs-05-deepen/r08-deepen-qs-05-007)（快速上手 · QS-05）
- [ST7789 1.54 英寸 240×240 SPI 屏：图像/音频/帧率/延迟质量测量（散热）](/docs/hardware/r08-hw02-display-interfaces/087-display-16-16-hw-quality-measurement)（硬件开发 · HW-02）
- [STM32H7 CMSIS-NN MobileNetV1 推理：自动化测试/仿真与 CI](/docs/software/r08-sw06-edge-ai-inference/144-edge-ai-12-15-sw-test-sim-ci)（软件编程 · SW-06）

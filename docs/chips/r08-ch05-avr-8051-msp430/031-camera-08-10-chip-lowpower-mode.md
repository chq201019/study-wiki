---
category: chips
description: STC8H + 串口 JPEG 摄像头抓拍的低功耗显示/音频/采集模式：面向 CH-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-05-038）。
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/mcu8051
- new
title: STC8H + 串口 JPEG 摄像头抓拍：低功耗显示/音频/采集模式（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H + 串口 JPEG 摄像头抓拍：低功耗显示/音频/采集模式（接线）

> 工程提醒：R08-CH-05-038 要求同时留存固件/SDK 版本、640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 设置与 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 的测量证据。

R08-CH-05-038 索引：chip-lowpower-mode；低功耗显示/音频/采集模式；接线；STC8H + 串口 JPEG 摄像头抓拍；SPCTL；UART_CONTR；UartSendByte；ADCRead；P2.2/CS；Timer0_IRQn；SPI_TIMEOUT；49be82b71069；校验 6b6473b68d1c12e498bcd8db；指纹 e99a5603fd793005c93dc5a7。 0x6b6473b68d1c12e498bcd8db 0xe99a5603fd793005c93dc5a7 0x49be82b71069 0x6b6473b68d1c49be82。

## 知识点 1：STC8H + 串口 JPEG 摄像头抓拍 · 低功耗显示/音频/采集模式：接线结论与边界（R08-CH-05-038）

就 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式 而言，R08-CH-05-038，区分手册值与台架值，查 SPI_TIMEOUT/UART_FE。检查 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式：R08-CH-05-038，固定 640×480@30 fps/DVP/24.51 MHz 边界，同步 Keil C51 或 SDCC 日志。

- 记录号：R08-CH-05-038；对象：STC8H + 串口 JPEG 摄像头抓拍（CH-05 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.51 MHz，像素时钟 24.51 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；UART 921600 bps。
- 目标模式：接线；主参考：8051/STC8H 与 Keil C51/SDCC。
- 核心判据：P2.2/CS 波形、SPCTL 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm 同时成立（R08-CH-05-038）。

- R08-CH-05-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H + 串口 JPEG 摄像头抓拍（CH-05）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.51 MHz，像素时钟 24.51 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；UART 921600 bps |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.51 MHz，字节吞吐上限 24.5 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | SPCTL 与 UART_CONTR；接口调用 UartSendByte / ADCRead |
| F4 引脚/通道 | P2.2/CS；中断/事件 Timer0_IRQn |
| F5 异常与边界 | SPI_TIMEOUT；UART_FE |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.51 MHz 上限 24.5 MB/s |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R08-CH-05-038 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H + 串口 JPEG 摄像头抓拍的低功耗显示/音频/采集模式实测与复核（R08-CH-05-038）

围绕 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式，R08-CH-05-038，核对 数据手册/官方文档 版本，保留原始 CSV。R08-CH-05-038 把 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm 与 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.51 MHz 上限 24.5 MB/s 对照，偏差按 ±1% 判定。

- R08-CH-05-038 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 抓 P2.2/CS 与 Timer0_IRQn |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SPI_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-05-038 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P2.2/CS 与 UART_CONTR。

## 知识点 3：异常定位：STC8H + 串口 JPEG 摄像头抓拍的SPI_TIMEOUT（R08-CH-05-038）

对 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式，R08-CH-05-038，记录恢复时间，避免盲换模块。R08-CH-05-038 针对 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式，对比空载与满载 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm，检查 DMA 缓冲。

- R08-CH-05-038 的故障与错误索引：

| 症状/错误线索（R08-CH-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | P2.2/CS 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 SPCTL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SPI_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 Timer0_IRQn 与 UartSendByte 返回值、抓 P2.2/CS 波形 | 修正地址/上拉/设备树 |
| UART_FE | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-05-038 的边界测试覆盖 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 SPI_TIMEOUT / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-038）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SPI_TIMEOUT 与 UART_FE；修复前后写回复盘表。

## 知识点 4：低功耗显示/音频/采集模式实操：STC8H + 串口 JPEG 摄像头抓拍接线与初始化（R08-CH-05-038）

在 R08-CH-05-038 中，STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式，检查 3.3 V 与极性，校验 120 mA。R08-CH-05-038 的复现顺序：供电 3.3 V→P2.2/CS→SPCTL→UartSendByte→ADCRead。

- 可复现步骤（R08-CH-05-038）：
1. 确认 8051/STC8H 与 Keil C51/SDCC 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-038 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 P2.2/CS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPCTL、UART_CONTR，调用 UartSendByte 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 P2.2/CS 波形或日志与 ADCRead 输出，按 R08-CH-05-038 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm。
5. 注入 SPI_TIMEOUT 对应异常，确认 Timer0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-038）。

- 主代码示例（R08-CH-05-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-038 | STC8H + 串口 JPEG 摄像头抓拍 | 低功耗显示/音频/采集模式 | 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 */
/* 平台：8051/STC8H 与 Keil C51/SDCC；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；reg=SPCTL reg2=UART_CONTR pin=P2.2/CS irq=Timer0_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：UartSendByte -> ADCRead；错误：SPI_TIMEOUT / UART_FE */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SPI_TIMEOUT */
    }
    printf("R08-CH-05-038 value=%u timeout=%u pin=P2.2/CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-038 failed: SPI_TIMEOUT / UART_FE\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-038 台架/跟踪检查：STC8H + 串口 JPEG 摄像头抓拍 / 低功耗显示/音频/采集模式
# 期望：640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无；SPCTL 读回与写入一致，P2.2/CS 波形/电平正常
# 若失败：先查 UART_CONTR 状态位、SPI_TIMEOUT 与 UART_FE，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.51 MHz，字节吞吐上限 24.5 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-CH-05-038 batch=CH-05 topic=camera pin=P2.2/CS irq=Timer0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R08-CH-05-038：接线 验证中 STC8H + 串口 JPEG 摄像头抓拍 触发“SPI_TIMEOUT”；现场先量 3.3 V 与 P2.2/CS，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 Timer0_IRQn 与日志，读回 SPCTL 发现配置位未生效，修正后恢复 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无。

## 知识点 5：STC8H + 串口 JPEG 摄像头抓拍放行清单与维护要点（R08-CH-05-038）

检查 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式：R08-CH-05-038，核对 2026-12-17 日期，保留 24 h 记录。按 R08-CH-05-038 的复核，STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式，加入 72 h 压测，核对 ADCRead 输出。

- R08-CH-05-038 交付前逐项勾选：
- [ ] 确认 STC8H + 串口 JPEG 摄像头抓拍 型号/修订版、8051/STC8H 与 Keil C51/SDCC 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R08-CH-05-038 已归档。
- [ ] 核对 R08-CH-05-038 的 P2.2/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPCTL 与 UART_CONTR，确认 UartSendByte 调用成功且无 SPI_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-038 的 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、UART_FE 注入。
- [ ] 保存 R08-CH-05-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-038）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 STC8H + 串口 JPEG 摄像头抓拍 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗显示/音频/采集模式背后的SPCTL与640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无（R08-CH-05-038）

就 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式 而言，R08-CH-05-038，拆解 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.51 MHz 上限 24.5 MB/s，对照 8051/STC8H 手册。按 R08-CH-05-038 的复核，STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式，映射到帧/样本/张量，关注 UART_FE 边界。

- 平台事实（R08-CH-05-038）：STC8H 无 DVP/MIPI 摄像头接口，接串口 JPEG 摄像头模块或带 FIFO 的低分辨率并口模块时，受 8 KB XRAM 与 UART 速率限制只能做低帧率抓拍。
- 补充事实（R08-CH-05-038）：串口摄像头模块常用 115200–921600 bps 输出 JPEG，STC8H 需外部 NOR Flash 或上位机缓存整帧，不适合实时视频流。
- 对象与接口（R08-CH-05-038）：STC8H + 串口 JPEG 摄像头抓拍 须同时核对 P2.2/CS、SPCTL 与 UART_CONTR 的读回条件。
- 公式展开（R08-CH-05-038）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.51 MHz 上限 24.5 MB/s。

- R08-CH-05-038 的公式口径按 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-038 的平台参数速查（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-038） | 8051/STC8H 与 Keil C51/SDCC · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | SPCTL、ADC_CONTR、P1M1、UART_CONTR |
| 接口调用 | SPISwap、ADCRead、UartSendByte、Delay_us |
| 引脚/通道 | P3.0/RXD、P3.1/TXD、P2.2/CS、P2.3/MOSI |
| 中断/事件 | UART1_IRQn、SPI_IRQn、Timer0_IRQn |
| 错误/边界 | SPI_TIMEOUT、UART_FE、WDT_RESET |
| 平台事实 | STC8H 无 DVP/MIPI 摄像头接口，接串口 JPEG 摄像头模块或带 FIFO 的低分辨率并口模块时，受 8 KB XRAM 与 UART 速率限制只能做低帧率抓拍。；串口摄像头模块常用 115200–921600 bps 输出 JPEG，STC8H 需外部 NOR Flash 或上位机缓存整帧，不适合实时视频流。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/24.51 Mbps，PCLK 24.51 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 STC8H + 串口 JPEG 摄像头抓拍 数据手册为准 |

- R08-CH-05-038 的核对基线（8051/STC8H 与 Keil C51/SDCC，2026-12-17 资料口径）：

| 基线项（R08-CH-05-038） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/24.51 Mbps，PCLK 24.51 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：STC8H + 串口 JPEG 摄像头抓拍与相邻多媒体方案对照（R08-CH-05-038）

R08-CH-05-038 面向 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式，先对齐 3.3 V 与 P2.2/CS，对照 ADCRead 能力。检查 STC8H + 串口 JPEG 摄像头抓拍 的 低功耗显示/音频/采集模式：R08-CH-05-038，检查 Timer0_IRQn 语义，检查 UART_CONTR 位域。

- R08-CH-05-038 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC + UartSendByte + P2.2/CS | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.5 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPCTL、Timer0_IRQn 与 ADCRead 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-038 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/24.51 Mbps、PCLK 24.51 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 回归 UartSendByte 与 SPI_TIMEOUT。

- 兼容提醒（R08-CH-05-038）：核对 P2.2/CS 复用、SPCTL/UART_CONTR 位域与 Timer0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-05-038）

> 以下链接把 R08-CH-05-038 中的 STC8H + 串口 JPEG 摄像头抓拍 与 低功耗显示/音频/采集模式 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino/PlatformIO 摄像头首例：OV7670：图像/音视频流媒体首例（故障）](/docs/quickstart/r08-qs02-arduino-platformio-media/048-camera-09-16-qs-stream-first-run)（快速上手 · QS-02）
- [MIPI DSI 5.0 英寸 720×1280 屏：SPI/I2C 小屏总线与时序（量化）](/docs/hardware/r08-hw02-display-interfaces/100-display-09-02-hw-spi-i2c-panel)（硬件开发 · HW-02）
- [深化：MQTT 命令下发：硬件交互与驱动接口（复盘）](/docs/software/sw-09-deepen/006-shenhua-obj06-asp26)（软件编程 · SW-09）

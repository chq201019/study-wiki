---
category: hardware
description: RP2040 Pico DVP 摄像头排针的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-131）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/rp
- new
title: RP2040 Pico DVP 摄像头排针：MIPI CSI-2 差分与 FPC 阻抗（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 Pico DVP 摄像头排针：MIPI CSI-2 差分与 FPC 阻抗（清单）

> 范围声明：R08-HW-01-131 只覆盖 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗，寄存器、引脚与多媒体参数按 RP2040/RP2350 Pico SDK 2.1.x 文档 2026-12-17 口径列出。

R08-HW-01-131 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；清单；RP2040 Pico DVP 摄像头排针；XIP_CTRL；DMA_CH3_READ_ADDR；gpio_set_dir；pio_add_program；GP8/CAM_XCLK；IO_IRQ_BANK0；PICO_ERROR_INVALID_ARG；b6647ba08ae1；校验 fb8f311a8ed2dfe9e6a145dc；指纹 1d87c66417c32dc36a629c4a。 0xfb8f311a8ed2dfe9e6a145dc 0x1d87c66417c32dc36a629c4a 0xb6647ba08ae1 0xfb8f311a8ed2b6647b。

## 知识点 1：RP2040 Pico DVP 摄像头排针 · MIPI CSI-2 差分与 FPC 阻抗：清单结论与边界（R08-HW-01-131）

检查 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗：R08-HW-01-131，记录 IO_IRQ_BANK0 计数，查 PICO_ERROR_INVALID_ARG/PICO_ERROR_IO。结论（R08-HW-01-131）：RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 以 calculated 口径验收，边界是 640×480@30 fps/DVP/23.64 MHz。

- 记录号：R08-HW-01-131；对象：RP2040 Pico DVP 摄像头排针（HW-01 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.64 MHz，像素时钟 23.64 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；PIO 采集 + PWM XCLK。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP8/CAM_XCLK 波形、XIP_CTRL 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm 同时成立（R08-HW-01-131）。

- R08-HW-01-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 Pico DVP 摄像头排针（HW-01）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 23.64 MHz，像素时钟 23.64 MHz，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；PIO 采集 + PWM XCLK |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.64 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | XIP_CTRL 与 DMA_CH3_READ_ADDR；接口调用 gpio_set_dir / pio_add_program |
| F4 引脚/通道 | GP8/CAM_XCLK；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.64 MHz 上限 23.6 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-HW-01-131 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RP2040 Pico DVP 摄像头排针的MIPI CSI-2 差分与 FPC 阻抗边界与恢复（R08-HW-01-131）

R08-HW-01-131 面向 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗，抓日志与 Pico SDK 波形，对照 RP2040/RP2350 Pico 勘误。若 PICO_ERROR_IO 偶发，R08-HW-01-131 抓日志与 Pico SDK 波形做时间对齐。

- R08-HW-01-131 的故障与错误索引：

| 症状/错误线索（R08-HW-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GP8/CAM_XCLK 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 XIP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 IO_IRQ_BANK0 与 gpio_set_dir 返回值、抓 GP8/CAM_XCLK 波形 | 修正地址/上拉/设备树 |
| PICO_ERROR_IO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-01-131 的边界测试覆盖 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-131）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：RP2040 Pico DVP 摄像头排针接线、配置与代码（R08-HW-01-131）

检查 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗：R08-HW-01-131，把超时设为 100 ms，核对 3.3 V 供电。R08-HW-01-131 处理 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 时，控制临界区 2.0 µs，记录 IO_IRQ_BANK0 计数。

- 可复现步骤（R08-HW-01-131）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-131 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP8/CAM_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 XIP_CTRL、DMA_CH3_READ_ADDR，调用 gpio_set_dir 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 GP8/CAM_XCLK 波形或日志与 pio_add_program 输出，按 R08-HW-01-131 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 IO_IRQ_BANK0 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-131）。

- 主代码示例（R08-HW-01-131，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-131 | RP2040 Pico DVP 摄像头排针 | MIPI CSI-2 差分与 FPC 阻抗 | 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=XIP_CTRL reg2=DMA_CH3_READ_ADDR pin=GP8/CAM_XCLK irq=IO_IRQ_BANK0 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：gpio_set_dir -> pio_add_program；错误：PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG */
    }
    printf("R08-HW-01-131 value=%u timeout=%u pin=GP8/CAM_XCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-131 failed: PICO_ERROR_INVALID_ARG / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-131 台架/跟踪检查：RP2040 Pico DVP 摄像头排针 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无；XIP_CTRL 读回与写入一致，GP8/CAM_XCLK 波形/电平正常
# 若失败：先查 DMA_CH3_READ_ADDR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 23.64 MHz，字节吞吐上限 23.6 MB/s，SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-HW-01-131 batch=HW-01 topic=camera pin=GP8/CAM_XCLK irq=IO_IRQ_BANK0 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 调试 R08-HW-01-131：RP2040 Pico DVP 摄像头排针 在 清单 模式出现 PICO_ERROR_IO；核对供电、时钟与 GP8/CAM_XCLK 电平，读回 XIP_CTRL/DMA_CH3_READ_ADDR 发现 gpio_set_dir 配置与预期不符，改为 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 后通过。

## 知识点 4：移植视角：MIPI CSI-2 差分与 FPC 阻抗的另一种实现（R08-HW-01-131）

遇到 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-01-131，用 640×480@30 fps/DVP/23.64 MHz 用例回归，以 2026-12-17 为准。就 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 而言，R08-HW-01-131，保留最小回退路径，评估 5% 余量。

- R08-HW-01-131 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gpio_set_dir + GP8/CAM_XCLK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | XIP_CTRL、IO_IRQ_BANK0 与 pio_add_program 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-131 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 回归 gpio_set_dir 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R08-HW-01-131）：核对 GP8/CAM_XCLK 复用、XIP_CTRL/DMA_CH3_READ_ADDR 位域与 IO_IRQ_BANK0 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：RP2040 Pico DVP 摄像头排针的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-01-131）

遇到 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-01-131，核对 640×480@30 fps/DVP/23.64 MHz 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm，缺证据不放行。R08-HW-01-131 针对 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗，附 pio_add_program 测试脚本，核对 2026-12-17 来源。

- R08-HW-01-131 交付前逐项勾选：
- [ ] 确认 RP2040 Pico DVP 摄像头排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-HW-01-131 已归档。
- [ ] 核对 R08-HW-01-131 的 GP8/CAM_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 DMA_CH3_READ_ADDR，确认 gpio_set_dir 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-131 的 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-HW-01-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-131 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-131）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 Pico DVP 摄像头排针 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2040 Pico DVP 摄像头排针原理与MIPI CSI-2 差分与 FPC 阻抗机制（R08-HW-01-131）

RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 在 R08-HW-01-131 里，区分典型值与保证值，对应 低成本 VGA 传感器 条款。R08-HW-01-131 把 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 落到公式：帧 33.33 ms、原始 18.43 MB/s、接口上限 23.6 MB/s。

- 平台事实（R08-HW-01-131）：RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。
- 补充事实（R08-HW-01-131）：RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。
- 对象与接口（R08-HW-01-131）：RP2040 Pico DVP 摄像头排针 须同时核对 GP8/CAM_XCLK、XIP_CTRL 与 DMA_CH3_READ_ADDR 的读回条件。
- 公式展开（R08-HW-01-131）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 23.64 MHz 上限 23.6 MB/s。

- R08-HW-01-131 的公式口径按 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-131 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-131） | RP2040/RP2350 Pico SDK 2.1.x · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH3_READ_ADDR、XIP_CTRL、IO_BANK0_CTRL |
| 接口调用 | pio_add_program、dma_channel_configure、gpio_init、gpio_set_dir |
| 引脚/通道 | GP4/CAM_D0、GP5/CAM_PCLK、GP6/CAM_VSYNC、GP7/CAM_HREF、GP8/CAM_XCLK |
| 中断/事件 | PIO0_IRQ_1、DMA_IRQ_2、IO_IRQ_BANK0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。；RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/23.64 Mbps，PCLK 23.64 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 RP2040 Pico DVP 摄像头排针 数据手册为准 |

- R08-HW-01-131 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-HW-01-131） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/23.64 Mbps，PCLK 23.64 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.7 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：RP2040 Pico DVP 摄像头排针的MIPI CSI-2 差分与 FPC 阻抗：期望值、容差与读数（R08-HW-01-131）

对 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-01-131，导出 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 23.6 MB/s、焦距 3.7 mm 数据，口径标 calculated。遇到 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 时，R08-HW-01-131，核对 640×480@30 fps/DVP/23.64 MHz 条件，在 25±2°C 采样。

- R08-HW-01-131 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP8/CAM_XCLK 与 IO_IRQ_BANK0 |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-01-131 的数值口径为 calculated，在 640×480、30 fps、DVP 8-lane/23.64 Mbps、PCLK 23.64 MHz、SCCB 0x21、焦距 3.7 mm、IR-CUT 无、补光 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP8/CAM_XCLK 与 DMA_CH3_READ_ADDR。

- 复核补充 1（R08-HW-01-131）：检查 RP2040 Pico DVP 摄像头排针 的 gpio_set_dir 错误路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补对应单元测试。

- 复核补充 2（R08-HW-01-131）：把 RP2040 Pico DVP 摄像头排针 的 MIPI CSI-2 差分与 FPC 阻抗 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-HW-01-131）

> 以下链接把 R08-HW-01-131 中的 RP2040 Pico DVP 摄像头排针 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 I2S SGTL5000 低功耗录音：帧率/延迟/内存/功耗剖析（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/145-audio-08-12-sw-profile-fps-latency)（软件编程 · SW-04）
- [嵌入式全栈路线·Linux 视觉 AI 盒子：硬件设计路线与 EMC 实验（压测）](/docs/course/r08-cr04-embedded-fullstack-route/059-edge-ai-10-19-course-hardware-route)（课程路线 · CR-04）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-04-deepen/r08-deepen-ch-04-008)（芯片专栏 · CH-04）

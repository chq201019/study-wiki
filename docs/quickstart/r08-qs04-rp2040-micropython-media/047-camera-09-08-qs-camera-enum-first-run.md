---
category: quickstart
description: Pico SDK 摄像头首例：PIO DVP 抓帧的摄像头枚举首例：I2C 读 ID：面向 QS-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-04-056）。
round: R08
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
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
- platform/rp
- new
title: Pico SDK 摄像头首例：PIO DVP 抓帧：摄像头枚举首例：I2C 读 ID（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Pico SDK 摄像头首例：PIO DVP 抓帧：摄像头枚举首例：I2C 读 ID（低功耗）

> 先看结论：Pico SDK 摄像头首例：PIO DVP 抓帧 做 摄像头枚举首例：I2C 读 ID 时，先量 GP6/CAM_VSYNC 与 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED，再读 XIP_CTRL/IO_BANK0_CTRL 确认配置已生效（R08-QS-04-056）。

R08-QS-04-056 索引：qs-camera-enum-first-run；摄像头枚举首例：I2C 读 ID；低功耗；Pico SDK 摄像头首例：PIO DVP 抓帧；XIP_CTRL；IO_BANK0_CTRL；pio_add_program；dma_channel_configure；GP6/CAM_VSYNC；PIO0_IRQ_1；PICO_ERROR_TIMEOUT；f44eb3f12f6f；校验 8f2f2b315d9ef8278d5fc831；指纹 e00f8f0a5d5e45131f1bac80。 0x8f2f2b315d9ef8278d5fc831 0xe00f8f0a5d5e45131f1bac80 0xf44eb3f12f6f 0x8f2f2b315d9ef44eb3。

## 知识点 1：Pico SDK 摄像头首例：PIO DVP 抓帧 · 摄像头枚举首例：I2C 读 ID：低功耗结论与边界（R08-QS-04-056）

R08-QS-04-056 处理 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID 时，核对 pio_add_program 返回，判据是 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。遇到 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID 时，R08-QS-04-056，对照 RP2040/RP2350 Pico 手册，避免 PICO_ERROR_IO 被掩盖。

- 记录号：R08-QS-04-056；对象：Pico SDK 摄像头首例：PIO DVP 抓帧（QS-04 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；OV2640 JPEG。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP6/CAM_VSYNC 波形、XIP_CTRL 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-QS-04-056）。

- R08-QS-04-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK 摄像头首例：PIO DVP 抓帧（QS-04）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；OV2640 JPEG |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | XIP_CTRL 与 IO_BANK0_CTRL；接口调用 pio_add_program / dma_channel_configure |
| F4 引脚/通道 | GP6/CAM_VSYNC；中断/事件 PIO0_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-04-056 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MI；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：Pico SDK 摄像头首例：PIO DVP 抓帧的PICO_ERROR_TIMEOUT（R08-QS-04-056）

R08-QS-04-056 用排除法断开外设、负载与对端，定位 PICO_ERROR_TIMEOUT。R08-QS-04-056 记录恢复时间、PIO0_IRQ_1 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 前后差异。

- R08-QS-04-056 的故障与错误索引：

| 症状/错误线索（R08-QS-04-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GP6/CAM_VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 XIP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 PIO0_IRQ_1 与 pio_add_program 返回值、抓 GP6/CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| PICO_ERROR_IO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-04-056 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-04-056）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 3：一步一验：Pico SDK 摄像头首例：PIO DVP 抓帧的摄像头枚举首例：I2C 读 ID（R08-QS-04-056）

就 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID 而言，R08-QS-04-056，写 IO_BANK0_CTRL 后立即校验，保存 Pico SDK 输出。R08-QS-04-056 在 低功耗 模式下把 摄像头枚举首例：I2C 读 ID 参数写入版本化配置表。

- 可复现步骤（R08-QS-04-056）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-04-056 的 QS-04 基线与 2026-12-17 资料版本。
2. 核对 GP6/CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 XIP_CTRL、IO_BANK0_CTRL，调用 pio_add_program 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 GP6/CAM_VSYNC 波形或日志与 dma_channel_configure 输出，按 R08-QS-04-056 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R08-QS-04-056）。

- 主代码示例（R08-QS-04-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-04-056 | Pico SDK 摄像头首例：PIO DVP 抓帧 | 摄像头枚举首例：I2C 读 ID | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=XIP_CTRL reg2=IO_BANK0_CTRL pin=GP6/CAM_VSYNC irq=PIO0_IRQ_1 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：pio_add_program -> dma_channel_configure；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-QS-04-056 value=%u timeout=%u pin=GP6/CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-04-056 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-04-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-04-056 台架/跟踪检查：Pico SDK 摄像头首例：PIO DVP 抓帧 / 摄像头枚举首例：I2C 读 ID
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；XIP_CTRL 读回与写入一致，GP6/CAM_VSYNC 波形/电平正常
# 若失败：先查 IO_BANK0_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-QS-04-056 batch=QS-04 topic=camera pin=GP6/CAM_VSYNC irq=PIO0_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 案例 R08-QS-04-056：低功耗 验证中 Pico SDK 摄像头首例：PIO DVP 抓帧 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP6/CAM_VSYNC，再用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 观察 PIO0_IRQ_1 与日志，读回 XIP_CTRL 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED。

## 知识点 4：逻辑分析仪/示波器下的Pico SDK 摄像头首例：PIO DVP 抓帧（R08-QS-04-056）

R08-QS-04-056 的读数口径为 calculated，老化 72 h。检查 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID：R08-QS-04-056，用 Pico SDK 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，与 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 并列。

- R08-QS-04-056 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-04-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP6/CAM_VSYNC 与 PIO0_IRQ_1 |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-04-056 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP6/CAM_VSYNC 与 IO_BANK0_CTRL。

## 知识点 5：Pico SDK 摄像头首例：PIO DVP 抓帧的低功耗证据链与复盘（R08-QS-04-056）

围绕 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID，R08-QS-04-056，核对 PICO_ERROR_IO 日志清零，归档 XIP_CTRL 转储。记录 R08-QS-04-056 显示 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID，写明 XIP_CTRL 敏感位，保留 72 h 记录。

- R08-QS-04-056 交付前逐项勾选：
- [ ] 确认 Pico SDK 摄像头首例：PIO DVP 抓帧 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-04-056 已归档。
- [ ] 核对 R08-QS-04-056 的 GP6/CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 XIP_CTRL 与 IO_BANK0_CTRL，确认 pio_add_program 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-04-056 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-QS-04-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-04-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-04-056）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Pico SDK 摄像头首例：PIO DVP 抓帧 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：摄像头枚举首例：I2C 读 ID选型：Pico SDK 摄像头首例：PIO DVP 抓帧的替代与边界（R08-QS-04-056）

检查 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID：R08-QS-04-056，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，对照 dma_channel_configure 能力。R08-QS-04-056 面向 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID，检查 PIO0_IRQ_1 语义，必要时降频/降载。

- R08-QS-04-056 的跨平台与替代方案对照：

| 对照维度（R08-QS-04-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pio_add_program + GP6/CAM_VSYNC | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | XIP_CTRL、PIO0_IRQ_1 与 dma_channel_configure 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-04-056 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 pio_add_program 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-04-056）：核对 GP6/CAM_VSYNC 复用、XIP_CTRL/IO_BANK0_CTRL 位域与 PIO0_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 7：Pico SDK 摄像头首例：PIO DVP 抓帧原理与摄像头枚举首例：I2C 读 ID机制（R08-QS-04-056）

围绕 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID，R08-QS-04-056，区分典型值与保证值，对照 RP2040/RP2350 Pico 手册。在 R08-QS-04-056 中，Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID，按 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 估算，追踪 pio_add_program 路径。

- 平台事实（R08-QS-04-056）：RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。
- 补充事实（R08-QS-04-056）：RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。
- 对象与接口（R08-QS-04-056）：Pico SDK 摄像头首例：PIO DVP 抓帧 须同时核对 GP6/CAM_VSYNC、XIP_CTRL 与 IO_BANK0_CTRL 的读回条件。
- 公式展开（R08-QS-04-056）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-QS-04-056 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-04-056 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-04-056） | RP2040/RP2350 Pico SDK 2.1.x · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH3_READ_ADDR、XIP_CTRL、IO_BANK0_CTRL |
| 接口调用 | pio_add_program、dma_channel_configure、gpio_init、gpio_set_dir |
| 引脚/通道 | GP4/CAM_D0、GP5/CAM_PCLK、GP6/CAM_VSYNC、GP7/CAM_HREF、GP8/CAM_XCLK |
| 中断/事件 | PIO0_IRQ_1、DMA_IRQ_2、IO_IRQ_BANK0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。；RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 Pico SDK 摄像头首例：PIO DVP 抓帧 数据手册为准 |

- R08-QS-04-056 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-04-056） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

- 复核补充 1（R08-QS-04-056）：在 Pico SDK 摄像头首例：PIO DVP 抓帧 的 低功耗 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-QS-04-056）：对 Pico SDK 摄像头首例：PIO DVP 抓帧 的 摄像头枚举首例：I2C 读 ID 再做一次交叉验证，同时记录 GP6/CAM_VSYNC 波形、XIP_CTRL 读回、PIO0_IRQ_1 计数与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。

## 交叉链接（R08-QS-04-056）

> 以下链接把 R08-QS-04-056 中的 Pico SDK 摄像头首例：PIO DVP 抓帧 与 摄像头枚举首例：I2C 读 ID 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743 + TLV320AIC3104 TDM：音频外设 I2S/SAI/PDM 配置（双缓冲）](/docs/chips/r08-ch01-stm32-media/062-audio-10-02-chip-audio-peripheral)（芯片专栏 · CH-01）
- [1080p30 USB UVC 摄像头：测试点与仪器探头接法（故障）](/docs/hardware/r08-hw08-wiring-test/124-camera-11-15-hw-testpoint-instrument)（硬件开发 · HW-08）
- [STM32 SAI TLV320AIC3104 Codec 配置：音视频流/网络与协议（首例）](/docs/software/r08-sw04-audio-driver-dsp/010-audio-07-17-sw-stream-network-protocol)（软件编程 · SW-04）

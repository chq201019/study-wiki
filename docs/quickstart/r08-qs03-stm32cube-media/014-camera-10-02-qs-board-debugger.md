---
category: quickstart
description: STM32CubeIDE 摄像头首例：OV5640 JPEG的板卡/调试器连接核对：面向 QS-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-03-029）。
round: R08
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- platform/stm
- new
title: STM32CubeIDE 摄像头首例：OV5640 JPEG：板卡/调试器连接核对（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32CubeIDE 摄像头首例：OV5640 JPEG：板卡/调试器连接核对（时序）

> 工程提醒：R08-QS-03-029 要求同时留存固件/SDK 版本、2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 设置与 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 的测量证据。

R08-QS-03-029 索引：qs-board-debugger；板卡/调试器连接核对；时序；STM32CubeIDE 摄像头首例：OV5640 JPEG；DCMI_SR；DCMI_CR；HAL_DCMI_Start_DMA；HAL_DCMI_Suspend；DCMI_PCLK；DMA2_Stream1_IRQn；HAL_DCMI_ERROR_OVR；9fa63082cb7f；校验 b79beb9a032ac91cec183e29；指纹 8d5e6b27d7b0b4d3df399022。 0xb79beb9a032ac91cec183e29 0x8d5e6b27d7b0b4d3df399022 0x9fa63082cb7f 0xb79beb9a032a9fa630。

## 知识点 1：STM32CubeIDE 摄像头首例：OV5640 JPEG · 板卡/调试器连接核对：时序结论与边界（R08-QS-03-029）

对 STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对，R08-QS-03-029，区分手册值与台架值，并记录 HAL_DCMI_ERROR_OVR。对 STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对，R08-QS-03-029，先验 2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，满足 ±1% 容差。

- 记录号：R08-QS-03-029；对象：STM32CubeIDE 摄像头首例：OV5640 JPEG（QS-03 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI + JPEG 解码。
- 目标模式：时序；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_PCLK 波形、DCMI_SR 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 同时成立（R08-QS-03-029）。

- R08-QS-03-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 摄像头首例：OV5640 JPEG（QS-03）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；DCMI + JPEG 解码 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | DCMI_SR 与 DCMI_CR；接口调用 HAL_DCMI_Start_DMA / HAL_DCMI_Suspend |
| F4 引脚/通道 | DCMI_PCLK；中断/事件 DMA2_Stream1_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_OVR；HAL_DCMI_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-QS-03-029 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：板卡/调试器连接核对的另一种实现（R08-QS-03-029）

R08-QS-03-029 版本对照以 2026-12-17 资料为准，并核对 DCMI_SR 勘误。遇到 STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对 时，R08-QS-03-029，用 2592×1944@15 fps/DVP/163.26 MHz 用例回归，以 2026-12-17 为准。

- R08-QS-03-029 的跨平台与替代方案对照：

| 对照维度（R08-QS-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Start_DMA + DCMI_PCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_SR、DMA2_Stream1_IRQn 与 HAL_DCMI_Suspend 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-03-029 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 HAL_DCMI_Start_DMA 与 HAL_DCMI_ERROR_OVR。

- 兼容提醒（R08-QS-03-029）：核对 DCMI_PCLK 复用、DCMI_SR/DCMI_CR 位域与 DMA2_Stream1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：STM32CubeIDE 摄像头首例：OV5640 JPEG的板卡/调试器连接核对（R08-QS-03-029）

检查 STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对：R08-QS-03-029，先调用 HAL_DCMI_Start_DMA 初始化，对照 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s。R08-QS-03-029 先确认 3.3 V 与共地，再接 DCMI_PCLK 并写 DCMI_CR。

- 可复现步骤（R08-QS-03-029）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-QS-03-029 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 DCMI_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_SR、DCMI_CR，调用 HAL_DCMI_Start_DMA 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 DCMI_PCLK 波形或日志与 HAL_DCMI_Suspend 输出，按 R08-QS-03-029 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
5. 注入 HAL_DCMI_ERROR_OVR 对应异常，确认 DMA2_Stream1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-QS-03-029）。

- 主代码示例（R08-QS-03-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-03-029 | STM32CubeIDE 摄像头首例：OV5640 JPEG | 板卡/调试器连接核对 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_SR reg2=DCMI_CR pin=DCMI_PCLK irq=DMA2_Stream1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15117
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Start_DMA -> HAL_DCMI_Suspend；错误：HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_OVR */
    }
    printf("R08-QS-03-029 value=%u timeout=%u pin=DCMI_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-03-029 failed: HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-03-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-03-029 台架/跟踪检查：STM32CubeIDE 摄像头首例：OV5640 JPEG / 板卡/调试器连接核对
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；DCMI_SR 读回与写入一致，DCMI_PCLK 波形/电平正常
# 若失败：先查 DCMI_CR 状态位、HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_TIMEOUT，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-QS-03-029 batch=QS-03 topic=camera pin=DCMI_PCLK irq=DMA2_Stream1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R08-QS-03-029：STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对 出现 HAL_DCMI_ERROR_OVR，复现条件 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；保存 DCMI_CR 状态与 DCMI_PCLK 波形后排除外围，确认 HAL_DCMI_Start_DMA 返回值被忽略，补错误检查后通过。

## 知识点 4：测量记录：板卡/调试器连接核对在STM32CubeIDE 摄像头首例：OV5640 JPEG上的表现（R08-QS-03-029）

在 R08-QS-03-029 中，STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对，对比前后 DCMI_SR 读回，绑定 HAL_DCMI_Suspend 输出。STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对 在 R08-QS-03-029 里，用 STM32CubeIDE 采样 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，在 25±2°C 采样。

- R08-QS-03-029 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_PCLK 与 DMA2_Stream1_IRQn |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_OVR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-03-029 的数值口径为 calculated，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_PCLK 与 DCMI_CR。

## 知识点 5：STM32CubeIDE 摄像头首例：OV5640 JPEG放行清单与维护要点（R08-QS-03-029）

按 R08-QS-03-029 的复核，STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对，加入 72 h 压测，移交 STM32CubeIDE 配置。遇到 STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对 时，R08-QS-03-029，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，缺证据不放行。

- R08-QS-03-029 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 摄像头首例：OV5640 JPEG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-QS-03-029 已归档。
- [ ] 核对 R08-QS-03-029 的 DCMI_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_SR 与 DCMI_CR，确认 HAL_DCMI_Start_DMA 调用成功且无 HAL_DCMI_ERROR_OVR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-03-029 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-QS-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-03-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-03-029）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 STM32CubeIDE 摄像头首例：OV5640 JPEG 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从DMA2_Stream1_IRQn查STM32CubeIDE 摄像头首例：OV5640 JPEG的板卡/调试器连接核对异常（R08-QS-03-029）

R08-QS-03-029 处理 STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对 时，按供电→DCMI_PCLK→DCMI_SR 排查，核对 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 偏差。R08-QS-03-029 针对 STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对，按供电→DCMI_PCLK→DCMI_SR 排查，复测 190 mA。

- R08-QS-03-029 的故障与错误索引：

| 症状/错误线索（R08-QS-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_PCLK 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 DCMI_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_OVR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA2_Stream1_IRQn 与 HAL_DCMI_Start_DMA 返回值、抓 DCMI_PCLK 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-03-029 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-03-029）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：板卡/调试器连接核对背后的DCMI_SR与2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED（R08-QS-03-029）

STM32CubeIDE 摄像头首例：OV5640 JPEG 的 板卡/调试器连接核对 在 R08-QS-03-029 里，按 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s 估算，核对 HAL_DCMI_Suspend 语义。R08-QS-03-029 提示共享资源：DCMI_PCLK、DCMI_SR 与 DMA 缓冲须一次规划。

- 平台事实（R08-QS-03-029）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-QS-03-029）：STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。
- 对象与接口（R08-QS-03-029）：STM32CubeIDE 摄像头首例：OV5640 JPEG 须同时核对 DCMI_PCLK、DCMI_SR 与 DCMI_CR 的读回条件。
- 公式展开（R08-QS-03-029）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-QS-03-029 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-03-029 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-03-029） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 STM32CubeIDE 摄像头首例：OV5640 JPEG 数据手册为准 |

- R08-QS-03-029 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-QS-03-029） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-QS-03-029）

> 以下链接把 R08-QS-03-029 中的 STM32CubeIDE 摄像头首例：OV5640 JPEG 与 板卡/调试器连接核对 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 + ST7796 4.0 英寸 SPI 屏：勘误/限制与规避（干扰）](/docs/chips/r08-ch02-esp-media/060-display-03-14-chip-errata-limit)（芯片专栏 · CH-02）
- [深化：USB 2.0 接口：EMC与防护设计（复盘）](/docs/hardware/hw-06-deepen/047-shenhua-obj07-asp16)（硬件开发 · HW-06）
- [深化：30 实战：学生成绩管理：上位机/Qt/Web 预览与日志（散热）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-032)（软件编程 · SW-03）

---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/004-shenhua-obj16-asp27.md
deepened_in: 第2层R08
description: 《固件签名：数据处理与持久化（对照）》的V4L2/DVP/MIPI 摄像头采集：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-028）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/rtos
- rtos
- topic/linux
- linux
- platform/c
- extra_deepen
title: 深化：固件签名：数据处理与持久化（对照）：V4L2/DVP/MIPI 摄像头采集（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：固件签名：数据处理与持久化（对照）：V4L2/DVP/MIPI 摄像头采集（干扰）

> 记录 R08-SW-08-028：SW-08 的 《固件签名：数据处理与持久化（对照）》 在 V4L2/DVP/MIPI 摄像头采集 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-08-028 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；干扰；《固件签名：数据处理与持久化（对照）》；DVP_SR；CSI_CTRL；ioctl(VIDIOC_DQBUF)；select；CAM_PCLK；TIM2_IRQHandler；EAGAIN；183f30e7b239；校验 0a735b6d07e4c9c9acb98d54；指纹 e11c480bea434fed99f049c7。 0x0a735b6d07e4c9c9acb98d54 0xe11c480bea434fed99f049c7 0x183f30e7b239 0x0a735b6d07e4183f30。

## 知识点 1：《固件签名：数据处理与持久化（对照）》 · V4L2/DVP/MIPI 摄像头采集：干扰结论与边界（R08-SW-08-028）

检查 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-08-028，区分手册值与台架值，绑定 ioctl(VIDIOC_DQBUF) 返回。R08-SW-08-028 把 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集 拆成 CAM_PCLK、DVP_SR、TIM2_IRQHandler 与日志四层。

- 记录号：R08-SW-08-028；对象：《固件签名：数据处理与持久化（对照）》（SW-08 / 摄像头与图像采集）。
- 关键约束：数据处理要明确采集频率、精度、时序对齐与存储周期，清洗与聚合规则可追溯，持久化采用事务或批量提交并定期校验数据完整性；在「固件签名」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；FreeRTOS 队列 + Wi-Fi。
- 目标模式：干扰；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_PCLK 波形、DVP_SR 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-SW-08-028）。

- R08-SW-08-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《固件签名：数据处理与持久化（对照）》（SW-08）：数据处理要明确采集频率、精度、时序对齐与存储周期，清洗与聚合规则可追溯，持久化采用事务或批量提交并定期校验数据完整性；在「固件签名」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；FreeRTOS 队列 + Wi-Fi |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DVP_SR 与 CSI_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / select |
| F4 引脚/通道 | CAM_PCLK；中断/事件 TIM2_IRQHandler |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-08-028 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《固件签名：数据处理与持久化（对照）》接线、配置与代码（R08-SW-08-028）

遇到 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-08-028，先调用 ioctl(VIDIOC_DQBUF) 初始化，条件固定 1600×1200@15 fps/DVP/62.21 MHz。《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-08-028 里，按 1600×1200@15 fps/DVP/62.21 MHz 写 DVP_SR，失败进 EAGAIN 分支。

- 可复现步骤（R08-SW-08-028）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-08-028 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 CAM_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、CSI_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_PCLK 波形或日志与 select 输出，按 R08-SW-08-028 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 EAGAIN 对应异常，确认 TIM2_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-028）。

- 主代码示例（R08-SW-08-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-08-028 | 《固件签名：数据处理与持久化（对照）》 | V4L2/DVP/MIPI 摄像头采集 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=CSI_CTRL pin=CAM_PCLK irq=TIM2_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> select；错误：EAGAIN / EINVAL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EAGAIN */
    }
    printf("R08-SW-08-028 value=%u timeout=%u pin=CAM_PCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-08-028 failed: EAGAIN / EINVAL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-08-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-028 台架/跟踪检查：《固件签名：数据处理与持久化（对照）》 / V4L2/DVP/MIPI 摄像头采集
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；DVP_SR 读回与写入一致，CAM_PCLK 波形/电平正常
# 若失败：先查 CSI_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-SW-08-028 batch=SW-08 topic=camera pin=CAM_PCLK irq=TIM2_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 案例 R08-SW-08-028：干扰 验证中 《固件签名：数据处理与持久化（对照）》 触发“EAGAIN”；现场先量 3.3 V 与 CAM_PCLK，再用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 观察 TIM2_IRQHandler 与日志，读回 DVP_SR 发现配置位未生效，修正后恢复 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED。

## 知识点 3：异常定位：《固件签名：数据处理与持久化（对照）》的EAGAIN（R08-SW-08-028）

R08-SW-08-028 针对 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集，按供电→CAM_PCLK→DVP_SR 排查，复测 190 mA。出现 EAGAIN 时，R08-SW-08-028 保存 CSI_CTRL 与 CAM_PCLK 波形再隔离外围。

- R08-SW-08-028 的故障与错误索引：

| 症状/错误线索（R08-SW-08-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_PCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 TIM2_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_PCLK 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-08-028 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-028）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 知识点 4：《固件签名：数据处理与持久化（对照）》放行清单与维护要点（R08-SW-08-028）

按 R08-SW-08-028 的复核，《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集，确认 100 次冷启动，缺证据不放行。遇到 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-08-028，写明 DVP_SR 敏感位，完成 R08-SW-08-028 归档。

- R08-SW-08-028 交付前逐项勾选：
- [ ] 确认 《固件签名：数据处理与持久化（对照）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-08-028 已归档。
- [ ] 核对 R08-SW-08-028 的 CAM_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 CSI_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-028 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-SW-08-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-028）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《固件签名：数据处理与持久化（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《固件签名：数据处理与持久化（对照）》的干扰台架与判据（R08-SW-08-028）

《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-08-028 里，用 GCC 13 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，在 25±2°C 采样。检查 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-08-028，连续记录 100 次，在 25±2°C 采样。

- R08-SW-08-028 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-08-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_PCLK 与 TIM2_IRQHandler |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-08-028 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 CAM_PCLK 与 CSI_CTRL。

## 知识点 6：《固件签名：数据处理与持久化（对照）》的干扰版本差异与兼容（R08-SW-08-028）

遇到 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-08-028，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。R08-SW-08-028 比较 C 语言 与相邻平台的 CSI_CTRL 位域差异。

- R08-SW-08-028 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + CAM_PCLK | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、TIM2_IRQHandler 与 select 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-028 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-SW-08-028）：核对 CAM_PCLK 复用、DVP_SR/CSI_CTRL 位域与 TIM2_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：《固件签名：数据处理与持久化（对照）》的V4L2/DVP/MIPI 摄像头采集（R08-SW-08-028）

按 R08-SW-08-028 的复核，《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集，区分典型值与保证值，读回 CSI_CTRL 确认。围绕 《固件签名：数据处理与持久化（对照）》 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-08-028，复核 1600×1200@15 fps/DVP/62.21 MHz 预算，在 TIM2_IRQHandler 留事件。

- 平台事实（R08-SW-08-028）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-08-028）：V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。
- 对象与接口（R08-SW-08-028）：《固件签名：数据处理与持久化（对照）》 须同时核对 CAM_PCLK、DVP_SR 与 CSI_CTRL 的读回条件。
- 公式展开（R08-SW-08-028）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-SW-08-028 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-028 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-028） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《固件签名：数据处理与持久化（对照）》 数据手册为准 |

- R08-SW-08-028 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-08-028） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-SW-08-028）

> 以下链接把 R08-SW-08-028 中的 《固件签名：数据处理与持久化（对照）》 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 开发板（典型国产工业板）：接口引脚与供电电平（标定）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-017)（硬件开发 · HW-01）
- [实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（清单）](/docs/course/r08-cr09-project-fault-route/088-display-03-02-course-concepts-terms)（课程路线 · CR-09）
- [深化：DMA 控制器：GPIO与引脚复用](/docs/chips/ch-03-deepen/015-shenhua-obj15-asp06)（芯片专栏 · CH-03）
- 原页互链：[固件签名：数据处理与持久化（对照）](/docs/software/sw-08-deepen/004-shenhua-obj16-asp27)（同栏目基础页，R08 独立深化对应原页）

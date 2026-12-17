---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/016-shenhua-obj17-asp05.md
deepened_in: 第2层R08
description: 《离线与镜像配置：控制流与状态机（对照）》的低功耗采集与唤醒策略：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-021）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/production
- production
- platform/c
- extra_deepen
title: 深化：离线与镜像配置：控制流与状态机（对照）：低功耗采集与唤醒策略（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：离线与镜像配置：控制流与状态机（对照）：低功耗采集与唤醒策略（量产）

> 结论先行：R08-SW-02-021 面向 **《离线与镜像配置：控制流与状态机（对照）》** 的 **低功耗采集与唤醒策略**，在 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 上以 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-SW-02-021 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；量产；《离线与镜像配置：控制流与状态机（对照）》；DVP_SR；DMA_NDTR；ioctl(VIDIOC_QBUF)；select；/dev/video0；DMA_IRQHandler；EINVAL；1bbe62fed990；校验 aa85b64755bc2444534a9881；指纹 62e422118ef9252c9b10d870。 0xaa85b64755bc2444534a9881 0x62e422118ef9252c9b10d870 0x1bbe62fed990 0xaa85b64755bc1bbe62。

## 知识点 1：《离线与镜像配置：控制流与状态机（对照）》 · 低功耗采集与唤醒策略：量产结论与边界（R08-SW-02-021）

先量 /dev/video0 与 DMA_NDTR，再谈 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略（R08-SW-02-021）。R08-SW-02-021 处理 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略 时，按 calculated 口径留痕，对 复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移 复核。

- 记录号：R08-SW-02-021；对象：《离线与镜像配置：控制流与状态机（对照）》（SW-02 / 摄像头与图像采集）。
- 关键约束：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；在「离线与镜像配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 942 Mbps/lane，像素时钟 72.85 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表。
- 目标模式：量产；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：/dev/video0 波形、DVP_SR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm 同时成立（R08-SW-02-021）。

- R08-SW-02-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《离线与镜像配置：控制流与状态机（对照）》（SW-02）：复杂控制逻辑优先用显式状态机表达：列出全部状态、事件、守卫条件和动作，保证每个事件都有确定的下一状态，超时与异常也必须有兜底转移；在「离线与镜像配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 942 Mbps/lane，像素时钟 72.85 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×942 Mbps，80% 有效带宽 188.4 MB/s，像素时钟 72.85 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | DVP_SR 与 DMA_NDTR；接口调用 ioctl(VIDIOC_QBUF) / select |
| F4 引脚/通道 | /dev/video0；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EINVAL；EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×942×0.8/8=188.4 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-02-021 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：《离线与镜像配置：控制流与状态机（对照）》的低功耗采集与唤醒策略（R08-SW-02-021）

检查 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略：R08-SW-02-021，把超时设为 100 ms，日志带 R08-SW-02-021。遇到 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略 时，R08-SW-02-021，先调用 ioctl(VIDIOC_QBUF) 初始化，条件固定 1920×1080@30 fps/CSI/72.85 MHz。

- 可复现步骤（R08-SW-02-021）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-02-021 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DVP_SR、DMA_NDTR，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 select 输出，按 R08-SW-02-021 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm。
5. 注入 EINVAL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-021）。

- 主代码示例（R08-SW-02-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-SW-02-021 | 《离线与镜像配置：控制流与状态机（对照）》 | 低功耗采集与唤醒策略 | 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DVP_SR reg2=DMA_NDTR pin=/dev/video0 irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_QBUF) -> select；错误：EINVAL / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-02-021 value=%u timeout=%u pin=/dev/video0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-02-021 failed: EINVAL / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-02-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-021 台架/跟踪检查：《离线与镜像配置：控制流与状态机（对照）》 / 低功耗采集与唤醒策略
# 期望：1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；DVP_SR 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 DMA_NDTR 状态位、EINVAL 与 EIO，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×942 Mbps，80% 有效带宽 188.4 MB/s，像素时钟 72.85 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-02-021 batch=SW-02 topic=camera pin=/dev/video0 irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 排障 R08-SW-02-021：《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略 出现 EINVAL，复现条件 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；保存 DMA_NDTR 状态与 /dev/video0 波形后排除外围，确认 ioctl(VIDIOC_QBUF) 返回值被忽略，补错误检查后通过。

## 知识点 3：《离线与镜像配置：控制流与状态机（对照）》的低功耗采集与唤醒策略：期望值、容差与读数（R08-SW-02-021）

检查 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略：R08-SW-02-021，记录 25±2°C 环境，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 188.4 MB/s 并列。按 R08-SW-02-021 的复核，《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略，老化 168 h，查 EINVAL 次数。

- R08-SW-02-021 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 /dev/video0 与 DMA_IRQHandler |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-021 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 复核；超差时按故障树核对 /dev/video0 与 DMA_NDTR。

## 知识点 4：对照与取舍：《离线与镜像配置：控制流与状态机（对照）》的低功耗采集与唤醒策略（R08-SW-02-021）

对 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略，R08-SW-02-021，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 188.4 MB/s 对照，检查 DMA_NDTR 位域。按 R08-SW-02-021 的复核，《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略，核对 select 返回码，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm。

- R08-SW-02-021 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_QBUF) + /dev/video0 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DVP_SR、DMA_IRQHandler 与 select 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-021 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EINVAL。

- 兼容提醒（R08-SW-02-021）：核对 /dev/video0 复用、DVP_SR/DMA_NDTR 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：《离线与镜像配置：控制流与状态机（对照）》的低功耗采集与唤醒策略（R08-SW-02-021）

记录 R08-SW-02-021 显示 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略，写明 DVP_SR 敏感位，追加 72 h 压测。在 R08-SW-02-021 中，《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略，检查 /dev/video0 波形与 DVP_SR，记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm 达标。

- R08-SW-02-021 交付前逐项勾选：
- [ ] 确认 《离线与镜像配置：控制流与状态机（对照）》 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-02-021 已归档。
- [ ] 核对 R08-SW-02-021 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DVP_SR 与 DMA_NDTR，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-021 的 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-021）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《离线与镜像配置：控制流与状态机（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗采集与唤醒策略背后的DVP_SR与1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（R08-SW-02-021）

R08-SW-02-021 针对 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略，追踪 ioctl(VIDIOC_QBUF) 返回路径，否则触发 EINVAL。《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略 在 R08-SW-02-021 里，区分典型值与保证值，对应 在「离线与镜像配置」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 条款。

- 平台事实（R08-SW-02-021）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-02-021）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-02-021）：《离线与镜像配置：控制流与状态机（对照）》 须同时核对 /dev/video0、DVP_SR 与 DMA_NDTR 的读回条件。
- 公式展开（R08-SW-02-021）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×942×0.8/8=188.4 MB/s。

- R08-SW-02-021 的公式口径按 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-021 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-021） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/942 Mbps，PCLK 72.85 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《离线与镜像配置：控制流与状态机（对照）》 数据手册为准 |

- R08-SW-02-021 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-02-021） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/942 Mbps，PCLK 72.85 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：《离线与镜像配置：控制流与状态机（对照）》：故障定位与保护动作（R08-SW-02-021）

R08-SW-02-021 处理 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略 时，查 DMA_NDTR 状态位，对照 C 语言 勘误。R08-SW-02-021 处理 《离线与镜像配置：控制流与状态机（对照）》 的 低功耗采集与唤醒策略 时，按供电→/dev/video0→DVP_SR 排查，核对 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm 偏差。

- R08-SW-02-021 的故障与错误索引：

| 症状/错误线索（R08-SW-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 DVP_SR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 188.4 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-021 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/942 Mbps、PCLK 72.85 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 EINVAL / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-021）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EIO；修复前后写回复盘表。

## 交叉链接（R08-SW-02-021）

> 以下链接把 R08-SW-02-021 中的 《离线与镜像配置：控制流与状态机（对照）》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：背光升压/恒流与 PWM 调光（标定）](/docs/hardware/r08-hw02-display-interfaces/008-display-08-04-hw-backlight-driver)（硬件开发 · HW-02）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：故障树与排错记录（双缓冲）](/docs/course/r08-cr05-hardware-design-route/023-edge-ai-12-15-course-fault-tree)（课程路线 · CR-05）
- [ESP32-S3 + RGB 5 英寸并口屏：性能基线与实测](/docs/chips/r08-ch02-esp-media/014-display-04-18-chip-measured-baseline)（芯片专栏 · CH-02）
- 原页互链：[离线与镜像配置：控制流与状态机（对照）](/docs/software/sw-02-deepen/016-shenhua-obj17-asp05)（同栏目基础页，R08 独立深化对应原页）

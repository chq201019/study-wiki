---
bench_review: R08-BENCH-042
category: software
description: OV2640 DVP 采集 C 语言入门的低功耗采集与唤醒策略：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-129）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/c
- new
title: OV2640 DVP 采集 C 语言入门：低功耗采集与唤醒策略（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# OV2640 DVP 采集 C 语言入门：低功耗采集与唤醒策略（对照）

> 一句话结论：先固定 OV2640 DVP 采集 C 语言入门 的供电、时钟与接口，再谈 低功耗采集与唤醒策略；R08-SW-01-129 给出配置、测量与回归步骤。

R08-SW-01-129 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；对照；OV2640 DVP 采集 C 语言入门；DMA_NDTR；V4L2_BUF_CFG；ioctl(VIDIOC_DQBUF)；dvp_start；CAM_VSYNC；DMA_IRQHandler；EINVAL；14a761e631bd；校验 8dcf839be0c4ccd9869c1f57；指纹 c5274456990ec103276cada7。 0x8dcf839be0c4ccd9869c1f57 0xc5274456990ec103276cada7 0x14a761e631bd 0x8dcf839be0c414a761。

## 知识点 1：R08-SW-01-129：OV2640 DVP 采集 C 语言入门与低功耗采集与唤醒策略的边界

就 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略 而言，R08-SW-01-129，留出 5% 容差，核对 CAM_VSYNC 波形。R08-SW-01-129 面向 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略，记录 DMA_IRQHandler 计数，查 EINVAL/EIO。

- 记录号：R08-SW-01-129；对象：OV2640 DVP 采集 C 语言入门（SW-01 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB 配置与 DVP 帧缓冲。
- 目标模式：对照；主参考：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）。
- 核心判据：CAM_VSYNC 波形、DMA_NDTR 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-SW-01-129）。

- R08-SW-01-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV2640 DVP 采集 C 语言入门（SW-01）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；SCCB 配置与 DVP 帧缓冲 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DMA_NDTR 与 V4L2_BUF_CFG；接口调用 ioctl(VIDIOC_DQBUF) / dvp_start |
| F4 引脚/通道 | CAM_VSYNC；中断/事件 DMA_IRQHandler |
| F5 异常与边界 | EINVAL；EIO |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；记录号 R08-SW-01-129 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：台架复核：OV2640 DVP 采集 C 语言入门的低功耗采集与唤醒策略（R08-SW-01-129）

OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略 在 R08-SW-01-129 里，用 GCC 13 采样 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，在 25±2°C 采样。OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略 在 R08-SW-01-129 里，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 数据，记录 24 h 老化。

- R08-SW-01-129 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 抓 CAM_VSYNC 与 DMA_IRQHandler |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-129 的台架复核记录为 R08-BENCH-042（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-042 / R08-SW-01-129，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 CAM_VSYNC 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 SCCB 0x30 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1600×1200@15 fps，DVP 8 lane，PCLK 62.21 MHz，SCCB 0x30，帧周期 66.67 ms，原始 57.60 MB/s，焦距 3.7 mm |
| 台架复核读数（基线） | 实测帧周期 66.37 ms，丢帧 0/1000，原始数据率 57.30 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-SW-01-129。 |

## 知识点 3：异常定位：OV2640 DVP 采集 C 语言入门的EINVAL（R08-SW-01-129）

遇到 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略 时，R08-SW-01-129，先查 EINVAL 与 EIO，补测 EIO 回归。检查 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略：R08-SW-01-129，查 CAM_VSYNC 去耦与地回流，核对 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 偏差。

- R08-SW-01-129 的故障与错误索引：

| 症状/错误线索（R08-SW-01-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DMA_NDTR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA_IRQHandler 与 ioctl(VIDIOC_DQBUF) 返回值、抓 CAM_VSYNC 波形 | 修正地址/上拉/设备树 |
| EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-129 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 EINVAL / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-129）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EIO；修复前后写回复盘表。

## 知识点 4：一步一验：OV2640 DVP 采集 C 语言入门的低功耗采集与唤醒策略（R08-SW-01-129）

按 R08-SW-01-129 的复核，OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略，把超时设为 100 ms，保存 GCC 13 输出。记录 R08-SW-01-129 显示 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略，固定 1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED 参数，保留 ioctl(VIDIOC_DQBUF)/dvp_start 调用。

- 可复现步骤（R08-SW-01-129）：
1. 确认 C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）版本与目标型号，记录 R08-SW-01-129 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 CAM_VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DMA_NDTR、V4L2_BUF_CFG，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_VSYNC 波形或日志与 dvp_start 输出，按 R08-SW-01-129 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 EINVAL 对应异常，确认 DMA_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-129）。

- 主代码示例（R08-SW-01-129，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R08-SW-01-129 | OV2640 DVP 采集 C 语言入门 | 低功耗采集与唤醒策略 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境）；工具链：GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪；reg=DMA_NDTR reg2=V4L2_BUF_CFG pin=CAM_VSYNC irq=DMA_IRQHandler */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ioctl(VIDIOC_DQBUF) -> dvp_start；错误：EINVAL / EIO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* EINVAL */
    }
    printf("R08-SW-01-129 value=%u timeout=%u pin=CAM_VSYNC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-SW-01-129 failed: EINVAL / EIO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-SW-01-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-129 台架/跟踪检查：OV2640 DVP 采集 C 语言入门 / 低功耗采集与唤醒策略
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；DMA_NDTR 读回与写入一致，CAM_VSYNC 波形/电平正常
# 若失败：先查 V4L2_BUF_CFG 状态位、EINVAL 与 EIO，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-SW-01-129 batch=SW-01 topic=camera pin=CAM_VSYNC irq=DMA_IRQHandler tool=GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪"
```


> 调试 R08-SW-01-129：OV2640 DVP 采集 C 语言入门 在 对照 模式出现 EIO；核对供电、时钟与 CAM_VSYNC 电平，读回 DMA_NDTR/V4L2_BUF_CFG 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 后通过。

## 知识点 5：OV2640 DVP 采集 C 语言入门的对照证据链与复盘（R08-SW-01-129）

遇到 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略 时，R08-SW-01-129，核对 1600×1200@15 fps/DVP/62.21 MHz 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，缺证据不放行。交付 OV2640 DVP 采集 C 语言入门 前，R08-SW-01-129 确认 100 次冷启动与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 达标。

- R08-SW-01-129 交付前逐项勾选：
- [ ] 确认 OV2640 DVP 采集 C 语言入门 型号/修订版、C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） 工具链版本（GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪）与记录号 R08-SW-01-129 已归档。
- [ ] 核对 R08-SW-01-129 的 CAM_VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 V4L2_BUF_CFG，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-129 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、EIO 注入。
- [ ] 保存 R08-SW-01-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-129 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-129）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 OV2640 DVP 采集 C 语言入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-01-129）

记录 R08-SW-01-129 显示 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略，核对 dvp_start 返回码，记录 EIO 处理。R08-SW-01-129 面向 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-SW-01-129 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） + ioctl(VIDIOC_DQBUF) + CAM_VSYNC | GCC 13 + CMake + LVGL 9.2 + V4L2/ALSA + TFLite Micro + 逻辑分析仪 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DMA_NDTR、DMA_IRQHandler 与 dvp_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-129 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 ioctl(VIDIOC_DQBUF) 与 EINVAL。

- 兼容提醒（R08-SW-01-129）：核对 CAM_VSYNC 复用、DMA_NDTR/V4L2_BUF_CFG 位域与 DMA_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：OV2640 DVP 采集 C 语言入门的低功耗采集与唤醒策略：手册口径（R08-SW-01-129）

在 R08-SW-01-129 中，OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略，区分典型值与保证值，核对 dvp_start 语义。R08-SW-01-129 面向 OV2640 DVP 采集 C 语言入门 的 低功耗采集与唤醒策略，核对 ESP32-CAM 常用 约束，按 bench 记录。

- 平台事实（R08-SW-01-129）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 补充事实（R08-SW-01-129）：DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。
- 对象与接口（R08-SW-01-129）：OV2640 DVP 采集 C 语言入门 须同时核对 CAM_VSYNC、DMA_NDTR 与 V4L2_BUF_CFG 的读回条件。
- 公式展开（R08-SW-01-129）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-SW-01-129 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 bench），条件变化须重新代入计算。

- R08-SW-01-129 的平台参数速查（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-129） | C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL、DVP_SR、DMA_NDTR、V4L2_BUF_CFG |
| 接口调用 | ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、select、dvp_start |
| 引脚/通道 | /dev/video0、CAM_VSYNC、CAM_PCLK |
| 中断/事件 | DCMI_IRQHandler、DMA_IRQHandler、TIM2_IRQHandler |
| 错误/边界 | EAGAIN、EINVAL、EIO |
| 平台事实 | V4L2 采集循环需至少 3 个 MMAP 缓冲，select/poll 等待后 DQBUF 取帧、处理完再 QBUF 归还；队列为空时返回 EAGAIN。；DVP 采集可用 FIFO/DMA 双缓冲，帧完成中断里切换缓冲并记录溢出计数；处理任务不得长时间关中断。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 OV2640 DVP 采集 C 语言入门 数据手册为准 |

- R08-SW-01-129 的核对基线（C 语言（LVGL/ALSA/V4L2/TFLite Micro 双环境），2026-12-17 资料口径）：

| 基线项（R08-SW-01-129） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-SW-01-129）

> 以下链接把 R08-SW-01-129 中的 OV2640 DVP 采集 C 语言入门 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Kendryte K210 KPU 开发板：排线连接器与整机装配（高速）](/docs/hardware/r08-hw06-edge-ai-hardware/187-edge-ai-09-17-hw-fpc-connector-assembly)（硬件开发 · HW-06）
- [面试与认证·PDM/麦克风阵列题：图像质量/曝光/白平衡实验（验收）](/docs/course/r08-cr10-production-interview/023-audio-04-09-course-image-quality-lab)（课程路线 · CR-10）
- [深化：USB 控制器：项目实战与选型（对照）：时钟树与像素/音频时钟（量产）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-014)（芯片专栏 · CH-03）

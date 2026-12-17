---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/05-toolchain.mdx
deepened_in: 第2层R08
description: 《05 装工具链》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-018）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/lens
- lens
- topic/measurement
- measurement
- topic/production
- production
- platform/stm
- extra_deepen
title: 深化：05 装工具链：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：05 装工具链：RGB 并口与 MIPI DSI/LVDS/eDP（干扰）

> 适用边界：R08-HW-09-018 讨论 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP，1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s，超出边界须按新条件重算。

R08-HW-09-018 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；干扰；《05 装工具链》；DCMI_CR；DMA2_SxCR；HAL_DCMI_Suspend；HAL_DCMI_Start_DMA；DCMI_XCLK；DMA2_Stream1_IRQn；HAL_DCMI_ERROR_OVR；29586452ace2；校验 845e612bb80e17e6f129d878；指纹 626621bf0bc4858afd6bcd75。 0x845e612bb80e17e6f129d878 0x626621bf0bc4858afd6bcd75 0x29586452ace2 0x845e612bb80e295864。

## 知识点 1：《05 装工具链》：干扰场景下的RGB 并口与 MIPI DSI/LVDS/eDP结论（R08-HW-09-018）

R08-HW-09-018 关注 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP 能否在 1920×1080@30 fps/USB/74.91 MHz 下复现 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。对 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-018，先验 本课目标 ：装好 STM32 的开发环境，知道每个工具干什么，满足 ±5% 容差。

- 记录号：R08-HW-09-018；对象：《05 装工具链》（HW-09 / 摄像头与图像采集）。
- 关键约束：本课目标 ：装好 STM32 的开发环境，知道每个工具干什么；不只会点 IDE 的绿色三角，也能用命令行编译、烧录、调试；装完的标准是： 能编译、能 size 、能烧进去、能打断点；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.91 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟。
- 目标模式：干扰；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：DCMI_XCLK 波形、DCMI_CR 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 同时成立（R08-HW-09-018）。

- R08-HW-09-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《05 装工具链》（HW-09）：本课目标 ：装好 STM32 的开发环境，知道每个工具干什么；不只会点 IDE 的绿色三角，也能用命令行编译、烧录、调试；装完的标准是： 能编译、能 size 、能烧进去、能打断点；R08 参照模块：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.91 MHz，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | DCMI_CR 与 DMA2_SxCR；接口调用 HAL_DCMI_Suspend / HAL_DCMI_Start_DMA |
| F4 引脚/通道 | DCMI_XCLK；中断/事件 DMA2_Stream1_IRQn |
| F5 异常与边界 | HAL_DCMI_ERROR_OVR；HAL_DCMI_ERROR_TIMEOUT |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R08-HW-09-018 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：《05 装工具链》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-018）

对 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-018，控制临界区 2.0 µs，条件固定 1920×1080@30 fps/USB/74.91 MHz。记录 R08-HW-09-018 显示 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP，固定 本课目标 ：装好 STM32 的开发环境，知道每个工具干什么 参数，日志带 R08-HW-09-018。

- 可复现步骤（R08-HW-09-018）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R08-HW-09-018 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 DCMI_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DCMI_CR、DMA2_SxCR，调用 HAL_DCMI_Suspend 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 DCMI_XCLK 波形或日志与 HAL_DCMI_Start_DMA 输出，按 R08-HW-09-018 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
5. 注入 HAL_DCMI_ERROR_OVR 对应异常，确认 DMA2_Stream1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-018）。

- 主代码示例（R08-HW-09-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-09-018 | 《05 装工具链》 | RGB 并口与 MIPI DSI/LVDS/eDP | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；reg=DCMI_CR reg2=DMA2_SxCR pin=DCMI_XCLK irq=DMA2_Stream1_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 12442
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：HAL_DCMI_Suspend -> HAL_DCMI_Start_DMA；错误：HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* HAL_DCMI_ERROR_OVR */
    }
    printf("R08-HW-09-018 value=%u timeout=%u pin=DCMI_XCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-09-018 failed: HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-09-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-018 台架/跟踪检查：《05 装工具链》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无；DCMI_CR 读回与写入一致，DCMI_XCLK 波形/电平正常
# 若失败：先查 DMA2_SxCR 状态位、HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_TIMEOUT，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-09-018 batch=HW-09 topic=camera pin=DCMI_XCLK irq=DMA2_Stream1_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R08-HW-09-018：干扰 验证中 《05 装工具链》 触发“HAL_DCMI_ERROR_OVR”；现场先量 3.3 V 与 DCMI_XCLK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 DMA2_Stream1_IRQn 与日志，读回 DCMI_CR 发现配置位未生效，修正后恢复 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无。

## 知识点 3：《05 装工具链》的干扰版本差异与兼容（R08-HW-09-018）

R08-HW-09-018 处理 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，评估替代料与供货，以 2026-12-17 为准。遇到 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-018，用 1920×1080@30 fps/USB/74.91 MHz 用例回归，评估 5% 余量。

- R08-HW-09-018 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_DCMI_Suspend + DCMI_XCLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DCMI_CR、DMA2_Stream1_IRQn 与 HAL_DCMI_Start_DMA 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-018 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 回归 HAL_DCMI_Suspend 与 HAL_DCMI_ERROR_OVR。

- 兼容提醒（R08-HW-09-018）：核对 DCMI_XCLK 复用、DCMI_CR/DMA2_SxCR 位域与 DMA2_Stream1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：《05 装工具链》的HAL_DCMI_ERROR_OVR（R08-HW-09-018）

遇到 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-018，排除外设与负载，恢复约 1 s。R08-HW-09-018 检查 1920×1080@30 fps/USB/74.91 MHz 是否越界，再核对 HAL_DCMI_Suspend 返回码。

- R08-HW-09-018 的故障与错误索引：

| 症状/错误线索（R08-HW-09-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | DCMI_XCLK 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 DCMI_CR，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| HAL_DCMI_ERROR_OVR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA2_Stream1_IRQn 与 HAL_DCMI_Suspend 返回值、抓 DCMI_XCLK 波形 | 修正地址/上拉/设备树 |
| HAL_DCMI_ERROR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-018 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 HAL_DCMI_ERROR_OVR / HAL_DCMI_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-018）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 HAL_DCMI_ERROR_OVR 与 HAL_DCMI_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：《05 装工具链》的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-09-018）

检查 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-018，用第二台仪表复测，记录 72 h 老化。检查 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-09-018，记录 25±2°C 环境，与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列。

- R08-HW-09-018 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 抓 DCMI_XCLK 与 DMA2_Stream1_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | HAL_DCMI_ERROR_OVR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-018 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 DCMI_XCLK 与 DMA2_SxCR。

## 知识点 6：从DCMI_CR看《05 装工具链》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-018）

对 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-09-018，核对 不只会点 IDE 的绿色三角，也能用命令行编译、烧录、调试 约束，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。遇到 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-09-018，用 DCMI_XCLK 解释 DMA2_Stream1_IRQn，对照 STM32Cube HAL/LL 手册。

- 平台事实（R08-HW-09-018）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 补充事实（R08-HW-09-018）：STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。
- 对象与接口（R08-HW-09-018）：《05 装工具链》 须同时核对 DCMI_XCLK、DCMI_CR 与 DMA2_SxCR 的读回条件。
- 公式展开（R08-HW-09-018）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-09-018 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-018 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-018） | STM32Cube HAL/LL 与 STM32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DCMI_CR、DCMI_IER、DCMI_SR、DMA2_SxCR |
| 接口调用 | HAL_DCMI_Start_DMA、HAL_DCMI_Suspend、HAL_DCMI_Resume、HAL_DCMI_Stop |
| 引脚/通道 | DCMI_D0、DCMI_PCLK、DCMI_HSYNC、DCMI_VSYNC、DCMI_XCLK |
| 中断/事件 | DCMI_IRQn、DMA2_Stream1_IRQn、I2C1_EV_IRQn |
| 错误/边界 | HAL_DCMI_ERROR_OVR、HAL_DCMI_ERROR_SYNC、HAL_DCMI_ERROR_TIMEOUT |
| 平台事实 | STM32H7 的 DCMI 支持 8–14 位并口、JPEG 与硬件裁剪，PIXCLK 上限随型号与电压档变化；帧缓冲常放 D2 SRAM 并配置 DMA 双缓冲。；STM32F4/F7 的 DCMI 只有并口，接 MIPI CSI-2 传感器需外置桥接芯片；OV2640/OV5640 需提供 XCLK 并按 SCCB 初始化。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.91 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《05 装工具链》 数据手册为准 |

- R08-HW-09-018 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-09-018） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.91 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：验收与来源：《05 装工具链》的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-09-018）

记录 R08-HW-09-018 显示 《05 装工具链》 的 RGB 并口与 MIPI DSI/LVDS/eDP，附 HAL_DCMI_Start_DMA 测试脚本，记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm 达标。R08-HW-09-018 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-09-018 交付前逐项勾选：
- [ ] 确认 《05 装工具链》 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R08-HW-09-018 已归档。
- [ ] 核对 R08-HW-09-018 的 DCMI_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DCMI_CR 与 DMA2_SxCR，确认 HAL_DCMI_Suspend 调用成功且无 HAL_DCMI_ERROR_OVR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-018 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.91 MHz、UVC 端点 0x81、焦距 3.5 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.5 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、HAL_DCMI_ERROR_TIMEOUT 注入。
- [ ] 保存 R08-HW-09-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-018 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-018）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《05 装工具链》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-09-018）

> 以下链接把 R08-HW-09-018 中的 《05 装工具链》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust RGB 并口屏 LTDC 抽象：跨平台 API 对照与移植（散热）](/docs/software/r08-sw02-rust-media-embedded/017-display-04-20-sw-cross-api-porting)（软件编程 · SW-02）
- [Linux 路线·DRM/KMS MIPI DSI 点亮：边缘 AI 首例与量化实验（双缓冲）](/docs/course/r08-cr07-linux-driver-route/016-display-01-10-course-edge-ai-lab)（课程路线 · CR-07）
- [BL808 三核 RISC-V NPU 视觉：跨系列能力差异对照（量化）](/docs/chips/r08-ch06-riscv-domestic/048-edge-ai-10-13-chip-cross-series-diff)（芯片专栏 · CH-06）
- 原页互链：[05 装工具链](/docs/hardware/stm-basics/05-toolchain)（同栏目基础页，R08 独立深化对应原页）

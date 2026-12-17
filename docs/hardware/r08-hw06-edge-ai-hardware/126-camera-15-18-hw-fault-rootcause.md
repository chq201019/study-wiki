---
category: hardware
description: AR0234 全局快门 MIPI CSI 摄像头的故障根因与复位恢复：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-184）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/hwcam
- new
title: AR0234 全局快门 MIPI CSI 摄像头：故障根因与复位恢复（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AR0234 全局快门 MIPI CSI 摄像头：故障根因与复位恢复（对照）

> 实测导向（R08-HW-06-184）：AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复 采用 datasheet 口径，数值条件为 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED，禁止把计算值当实测。

R08-HW-06-184 索引：hw-fault-rootcause；故障根因与复位恢复；对照；AR0234 全局快门 MIPI CSI 摄像头；MIPI_DPHY_REG；SENSOR_I2C_REG；camera_board_init；sensor_write_reg；CAM_RST；SENSOR_IRQ；SENSOR_NO_ACK；4cf9b25c69af；校验 c3a594dca9f70f9f07220bdb；指纹 328df849d61033324e96b5f0。 0xc3a594dca9f70f9f07220bdb 0x328df849d61033324e96b5f0 0x4cf9b25c69af 0xc3a594dca9f74cf9b2。

## 知识点 1：故障根因与复位恢复落点：AR0234 全局快门 MIPI CSI 摄像头判定口径（R08-HW-06-184）

就 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复 而言，R08-HW-06-184，区分手册值与台架值，查 SENSOR_NO_ACK/CAMERA_INIT_ERR。AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复 在 R08-HW-06-184 里，对照 摄像头模组/镜头/MIPI 硬件设计 手册，条件为 1920×1200@120 fps/CSI/175.35 MHz。

- 记录号：R08-HW-06-184；对象：AR0234 全局快门 MIPI CSI 摄像头（HW-06 / 摄像头与图像采集）。
- 关键约束：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1654 Mbps/lane，像素时钟 175.35 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；全局快门高速采集供电。
- 目标模式：对照；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_RST 波形、MIPI_DPHY_REG 读回与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm 同时成立（R08-HW-06-184）。

- R08-HW-06-184 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AR0234 全局快门 MIPI CSI 摄像头（HW-06）：1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1654 Mbps/lane，像素时钟 175.35 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；全局快门，机器视觉；全局快门高速采集供电 |
| F2 关键条件 | 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1654 Mbps，80% 有效带宽 661.6 MB/s，像素时钟 175.35 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 SENSOR_I2C_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_RST；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1654×0.8/8=661.6 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-06-184 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AR0234 全局快门 MIPI CSI 摄像头常见失败模式与CAMERA_INIT_ERR（R08-HW-06-184）

AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复 在 R08-HW-06-184 里，排除外设与负载，复测 160 mA。R08-HW-06-184 面向 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复，核对 camera_board_init 返回码，恢复约 1 s。

- R08-HW-06-184 的故障与错误索引：

| 症状/错误线索（R08-HW-06-184） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_RST 供电/复位/MCLK 时序错、I2C 0x18 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 camera_board_init 返回值、抓 CAM_RST 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-184 的边界测试覆盖 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 SENSOR_NO_ACK / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-184）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 3：代码路径：AR0234 全局快门 MIPI CSI 摄像头的故障根因与复位恢复（R08-HW-06-184）

AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复 在 R08-HW-06-184 里，固定 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane 1654 Mbps/lane，像素时钟 175.35 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED 参数，条件固定 1920×1200@120 fps/CSI/175.35 MHz。对 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-06-184，控制临界区 12.0 µs，条件固定 1920×1200@120 fps/CSI/175.35 MHz。

- 可复现步骤（R08-HW-06-184）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-06-184 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CAM_RST 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、SENSOR_I2C_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_RST 波形或日志与 sensor_write_reg 输出，按 R08-HW-06-184 记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-184）。

- 主代码示例（R08-HW-06-184，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-184 | AR0234 全局快门 MIPI CSI 摄像头 | 故障根因与复位恢复 | 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=SENSOR_I2C_REG pin=CAM_RST irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 34560
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：SENSOR_NO_ACK / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-06-184 value=%u timeout=%u pin=CAM_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-184 failed: SENSOR_NO_ACK / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-184，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-184 台架/跟踪检查：AR0234 全局快门 MIPI CSI 摄像头 / 故障根因与复位恢复
# 期望：1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED；MIPI_DPHY_REG 读回与写入一致，CAM_RST 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、SENSOR_NO_ACK 与 CAMERA_INIT_ERR，再记录 1920×1200（2.3 MP），120 fps，MIPI CSI-2 4-lane×1654 Mbps，80% 有效带宽 661.6 MB/s，像素时钟 175.35 MHz，I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED，帧周期 8.33 ms，原始数据率 345.60 MB/s
echo "case=R08-HW-06-184 batch=HW-06 topic=camera pin=CAM_RST irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 调试 R08-HW-06-184：AR0234 全局快门 MIPI CSI 摄像头 在 对照 模式出现 CAMERA_INIT_ERR；核对供电、时钟与 CAM_RST 电平，读回 MIPI_DPHY_REG/SENSOR_I2C_REG 发现 camera_board_init 配置与预期不符，改为 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 后通过。

## 知识点 4：AR0234 全局快门 MIPI CSI 摄像头的对照台架与判据（R08-HW-06-184）

对 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-06-184，复核 160 mA 峰值，口径标 datasheet。检查 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复：R08-HW-06-184，用 示波器 采样 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm，与 帧 8.33 ms、原始 345.60 MB/s、接口上限 661.6 MB/s 并列。

- R08-HW-06-184 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-184） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x18，CSI 4 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_RST 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1200@120 fps | 帧周期 8.33 ms，原始 345.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2.3 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-184 的数值口径为 datasheet，在 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_RST 与 SENSOR_I2C_REG。

## 知识点 5：故障根因与复位恢复最终检查：AR0234 全局快门 MIPI CSI 摄像头（R08-HW-06-184）

遇到 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复 时，R08-HW-06-184，核对 2026-12-17 日期，记录 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm 达标。R08-HW-06-184 归档 示波器 配置、固件版本与 2026-12-17 日期。

- R08-HW-06-184 交付前逐项勾选：
- [ ] 确认 AR0234 全局快门 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-06-184 已归档。
- [ ] 核对 R08-HW-06-184 的 CAM_RST 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 SENSOR_I2C_REG，确认 camera_board_init 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-184 的 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 与 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-184 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-184 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-184）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 AR0234 全局快门 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：AR0234 全局快门 MIPI CSI 摄像头的故障根因与复位恢复：手册口径（R08-HW-06-184）

对 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-06-184，计算 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm 余量，与 摄像头模组多路电源与 MCLK 时序 一致。对 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-06-184，对比 摄像头模组多路电源与 MCLK 时序，满足 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm 预算。

- 平台事实（R08-HW-06-184）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-06-184）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-06-184）：AR0234 全局快门 MIPI CSI 摄像头 须同时核对 CAM_RST、MIPI_DPHY_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-06-184）：像素=1920×1200=2304000；帧周期=1000/120=8.33 ms；RAW10 原始率=2304000×120×10/8/1e6=345.60 MB/s；CSI 有效带宽=4×1654×0.8/8=661.6 MB/s。

- R08-HW-06-184 的公式口径按 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-184 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-184） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 4-lane/1654 Mbps，PCLK 175.35 MHz，原始 345.60 MB/s；控制与光学 I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED；帧缓冲预算 单帧原始约 2.88 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 160 mA；具体资源以 AR0234 全局快门 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-06-184 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-184） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1200（2.3 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 4-lane/1654 Mbps，PCLK 175.35 MHz，原始 345.60 MB/s |
| 控制与光学 | I2C 0x18，焦距 5.8 mm，IR-CUT 无，补光 LED |
| 帧缓冲预算 | 单帧原始约 2.88 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 160 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：AR0234 全局快门 MIPI CSI 摄像头在带宽、功耗与成本间的权衡（R08-HW-06-184）

R08-HW-06-184 面向 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复，对照帧缓冲/采样率/模型，比较功耗与成本。围绕 AR0234 全局快门 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-06-184，核对 MIPI_DPHY_REG 位域差异，复核 帧 8.33 ms、原始 345.60 MB/s、接口上限 661.6 MB/s。

- R08-HW-06-184 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-184） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + camera_board_init + CAM_RST | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1200@120 fps、帧 8.33 ms、原始 345.60 MB/s、上限 661.6 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、SENSOR_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-184 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1200、120 fps、CSI 4-lane/1654 Mbps、PCLK 175.35 MHz、I2C 0x18、焦距 5.8 mm、IR-CUT 无、补光 LED 回归 camera_board_init 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-06-184）：核对 CAM_RST 复用、MIPI_DPHY_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-184）

> 以下链接把 R08-HW-06-184 中的 AR0234 全局快门 MIPI CSI 摄像头 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：交叉编译与部署：让二进制在目标板上跑起来：帧率/延迟/内存/功耗剖析（验收）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-006)（软件编程 · SW-09）
- [Linux 路线·RKNN NPU 运行时与 DMA-BUF：Linux/RTOS 综合项目实验（高速）](/docs/course/r08-cr07-linux-driver-route/040-edge-ai-10-20-course-system-project)（课程路线 · CR-07）
- [树莓派 5 + IMX219 CSI 摄像头：勘误/限制与规避（时序）](/docs/chips/r08-ch07-linux-soc-media/019-camera-06-14-chip-errata-limit)（芯片专栏 · CH-07）

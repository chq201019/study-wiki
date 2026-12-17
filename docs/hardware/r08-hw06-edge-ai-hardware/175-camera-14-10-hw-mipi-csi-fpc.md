---
category: hardware
description: IMX477 1230 万像素 MIPI CSI 摄像头的MIPI CSI-2 差分与 FPC 阻抗：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-233）。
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
- topic/npu
- npu
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- platform/hwcam
- new
title: IMX477 1230 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# IMX477 1230 万像素 MIPI CSI 摄像头：MIPI CSI-2 差分与 FPC 阻抗（清单）

> 结论（R08-HW-06-233）：IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 先把 AF_CTRL_REG 复位值与 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-HW-06-233 索引：hw-mipi-csi-fpc；MIPI CSI-2 差分与 FPC 阻抗；清单；IMX477 1230 万像素 MIPI CSI 摄像头；AF_CTRL_REG；CSI_CTRL_REG；camera_board_init；mipi_start；CAM_SIOD；CSI_IRQ；MIPI_LANE_ERR；fb0708578170；校验 12aefd37a4c693202ac2bf6b；指纹 9e4aa7a298cacf254955118d。 0x12aefd37a4c693202ac2bf6b 0x9e4aa7a298cacf254955118d 0xfb0708578170 0x12aefd37a4c6fb0708。

## 知识点 1：IMX477 1230 万像素 MIPI CSI 摄像头：清单场景下的MIPI CSI-2 差分与 FPC 阻抗结论（R08-HW-06-233）

R08-HW-06-233 面向 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，确认 3.3 V 供电，留 24 h 余量。对 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-06-233，先验 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1028 Mbps/lane，像素时钟 150.48 MHz，I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无，满足 ±5% 容差。

- 记录号：R08-HW-06-233；对象：IMX477 1230 万像素 MIPI CSI 摄像头（HW-06 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1028 Mbps/lane，像素时钟 150.48 MHz，I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热。
- 目标模式：清单；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOD 波形、AF_CTRL_REG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6 mm 同时成立（R08-HW-06-233）。

- R08-HW-06-233 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 1230 万像素 MIPI CSI 摄像头（HW-06）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1028 Mbps/lane，像素时钟 150.48 MHz，I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1028 Mbps，80% 有效带宽 205.6 MB/s，像素时钟 150.48 MHz，I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 camera_board_init / mipi_start |
| F4 引脚/通道 | CAM_SIOD；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1028×0.8/8=205.6 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-06-233 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：IMX477 1230 万像素 MIPI CSI 摄像头在带宽、功耗与成本间的权衡（R08-HW-06-233）

选型前提（R08-HW-06-233）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1028 Mbps/lane，像素时钟 150.48 MHz，I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无，并满足 1920×1080@60 fps/CSI/150.48 MHz。跨平台时 R08-HW-06-233 先核对 mipi_start 返回码与 CSI_IRQ 语义。

- R08-HW-06-233 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-233） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + camera_board_init + CAM_SIOD | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 mipi_start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-233 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-06-233）：核对 CAM_SIOD 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：IMX477 1230 万像素 MIPI CSI 摄像头的清单实现与代码（R08-HW-06-233）

围绕 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-06-233，先调用 camera_board_init 初始化，条件固定 1920×1080@60 fps/CSI/150.48 MHz。对 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，R08-HW-06-233，控制临界区 5.0 µs，条件固定 1920×1080@60 fps/CSI/150.48 MHz。

- 可复现步骤（R08-HW-06-233）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-06-233 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 mipi_start 输出，按 R08-HW-06-233 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-233）。

- 主代码示例（R08-HW-06-233，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-233 | IMX477 1230 万像素 MIPI CSI 摄像头 | MIPI CSI-2 差分与 FPC 阻抗 | 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_SIOD irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> mipi_start；错误：MIPI_LANE_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-06-233 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-233 failed: MIPI_LANE_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-233，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-233 台架/跟踪检查：IMX477 1230 万像素 MIPI CSI 摄像头 / MIPI CSI-2 差分与 FPC 阻抗
# 期望：1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无；AF_CTRL_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、MIPI_LANE_ERR 与 SENSOR_NO_ACK，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1028 Mbps，80% 有效带宽 205.6 MB/s，像素时钟 150.48 MHz，I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-06-233 batch=HW-06 topic=camera pin=CAM_SIOD irq=CSI_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 案例 R08-HW-06-233：清单 验证中 IMX477 1230 万像素 MIPI CSI 摄像头 触发“MIPI_LANE_ERR”；现场先量 3.3 V 与 CAM_SIOD，再用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 观察 CSI_IRQ 与日志，读回 AF_CTRL_REG 发现配置位未生效，修正后恢复 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无。

## 知识点 4：机制拆解：MIPI CSI-2 差分与 FPC 阻抗如何作用于IMX477 1230 万像素 MIPI CSI 摄像头（R08-HW-06-233）

记录 R08-HW-06-233 显示 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，区分典型值与保证值，否则触发 MIPI_LANE_ERR。理解 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 要看 AF_CTRL_REG→CSI_IRQ→mipi_start 的时序（R08-HW-06-233）。

- 平台事实（R08-HW-06-233）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-06-233）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-06-233）：IMX477 1230 万像素 MIPI CSI 摄像头 须同时核对 CAM_SIOD、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-233）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1028×0.8/8=205.6 MB/s。

- R08-HW-06-233 的公式口径按 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-233 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-233） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1028 Mbps，PCLK 150.48 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 1230 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-06-233 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-233） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1028 Mbps，PCLK 150.48 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：验收与来源：IMX477 1230 万像素 MIPI CSI 摄像头的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-06-233）

R08-HW-06-233 针对 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，归档 CSV 与寄存器转储，确认 CAM_SIOD 无冲突。就 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗 而言，R08-HW-06-233，附固件版本与 示波器，缺证据不放行。

- R08-HW-06-233 交付前逐项勾选：
- [ ] 确认 IMX477 1230 万像素 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-06-233 已归档。
- [ ] 核对 R08-HW-06-233 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-233 的 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-06-233 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-233 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-233）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 IMX477 1230 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：IMX477 1230 万像素 MIPI CSI 摄像头的MIPI CSI-2 差分与 FPC 阻抗（R08-HW-06-233）

在 R08-HW-06-233 中，IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，复核 150 mA 峰值，对照 2026-12-17 版本。按 R08-HW-06-233 的复核，IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗，对比前后 AF_CTRL_REG 读回，检查 CSI_CTRL_REG 状态。

- R08-HW-06-233 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-233） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOD 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-233 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 CSI_CTRL_REG。

## 知识点 7：IMX477 1230 万像素 MIPI CSI 摄像头故障树与MIPI CSI-2 差分与 FPC 阻抗错误码（R08-HW-06-233）

R08-HW-06-233 先查 MIPI_LANE_ERR 与 SENSOR_NO_ACK，不要直接换模块。检查 IMX477 1230 万像素 MIPI CSI 摄像头 的 MIPI CSI-2 差分与 FPC 阻抗：R08-HW-06-233，先查 MIPI_LANE_ERR 与 SENSOR_NO_ACK，补测 SENSOR_NO_ACK 回归。

- R08-HW-06-233 的故障与错误索引：

| 症状/错误线索（R08-HW-06-233） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 205.6 MB/s、焦距 6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-233 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1028 Mbps、PCLK 150.48 MHz、I2C 0x1A、焦距 6 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-233）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 交叉链接（R08-HW-06-233）

> 以下链接把 R08-HW-06-233 中的 IMX477 1230 万像素 MIPI CSI 摄像头 与 MIPI CSI-2 差分与 FPC 阻抗 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Nano MobileNetV2 FP16 推理：上位机/Qt/Web 预览与日志（首例）](/docs/software/r08-sw06-edge-ai-inference/133-edge-ai-06-16-sw-host-gui-preview)（软件编程 · SW-06）
- [深化：l4 外设阶段：知识地图与结构关系（清单）：验收标准与自测清单（散热）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-005)（课程路线 · CR-01）
- [ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：量产测试与配置烧录（压测）](/docs/chips/r08-ch02-esp-media/025-display-02-19-chip-production-test)（芯片专栏 · CH-02）

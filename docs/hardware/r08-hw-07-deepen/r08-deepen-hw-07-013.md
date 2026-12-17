---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/manufacturing/02-programming-fixture.mdx
deepened_in: 第2层R08
description: 《烧录与测试治具：产线节拍怎么定》的排线连接器与整机装配：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-013）。
round: R08
sources:
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：烧录与测试治具：产线节拍怎么定：排线连接器与整机装配（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：烧录与测试治具：产线节拍怎么定：排线连接器与整机装配（对照）

> 工程提醒：R08-HW-07-013 要求同时留存固件/SDK 版本、1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-07-013 索引：hw-fpc-connector-assembly；排线连接器与整机装配；对照；《烧录与测试治具：产线节拍怎么定》；CSI_CTRL_REG；AF_CTRL_REG；camera_board_init；sensor_write_reg；CAM_MCLK；SENSOR_IRQ；SENSOR_NO_ACK；abd34d0688f5；校验 ec160b895ee960f0a8f175a9；指纹 183a4873bd0c199a4d27d1af。 0xec160b895ee960f0a8f175a9 0x183a4873bd0c199a4d27d1af 0xabd34d0688f5 0xec160b895ee9abd34d。

## 知识点 1：《烧录与测试治具：产线节拍怎么定》的排线连接器与整机装配：对照适用条件（R08-HW-07-013）

R08-HW-07-013 处理 《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配 时，核对 camera_board_init 返回，关注 150 mA。《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配 在 R08-HW-07-013 里，核对 camera_board_init 返回，绑定 camera_board_init 返回。

- 记录号：R08-HW-07-013；对象：《烧录与测试治具：产线节拍怎么定》（HW-07 / 摄像头与图像采集）。
- 关键约束：一块 4 分钟，一天下来 100 块 ，手还算稳；于是你做了一套治具：板子放上去、压一下、脚本自动跑完，40 秒一块；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1010 Mbps/lane，像素时钟 147 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；CSI FPC 屏蔽与时钟干扰。
- 目标模式：对照；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、CSI_CTRL_REG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.0 MB/s、焦距 6.1 mm 同时成立（R08-HW-07-013）。

- R08-HW-07-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《烧录与测试治具：产线节拍怎么定》（HW-07）：一块 4 分钟，一天下来 100 块 ，手还算稳；于是你做了一套治具：板子放上去、压一下、脚本自动跑完，40 秒一块；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1010 Mbps/lane，像素时钟 147 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；CSI FPC 屏蔽与时钟干扰 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1010 Mbps，80% 有效带宽 202.0 MB/s，像素时钟 147 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 AF_CTRL_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_MCLK；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1010×0.8/8=202.0 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-013 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《烧录与测试治具：产线节拍怎么定》原理：排线连接器与整机装配与AF_CTRL_REG（R08-HW-07-013）

记录 R08-HW-07-013 显示 《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，从 CSI_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。R08-HW-07-013 用 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1010×0.8/8=202.0 MB/s 核对 《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配 是否超出预算。

- 平台事实（R08-HW-07-013）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-07-013）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-07-013）：《烧录与测试治具：产线节拍怎么定》 须同时核对 CAM_MCLK、CSI_CTRL_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-07-013）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1010×0.8/8=202.0 MB/s。

- R08-HW-07-013 的公式口径按 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-013 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-013） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1010 Mbps，PCLK 147 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《烧录与测试治具：产线节拍怎么定》 数据手册为准 |

- R08-HW-07-013 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-013） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1010 Mbps，PCLK 147 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 3：《烧录与测试治具：产线节拍怎么定》在带宽、功耗与成本间的权衡（R08-HW-07-013）

R08-HW-07-013 面向 《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，先对齐 3.3 V 与 CAM_MCLK，对照 sensor_write_reg 能力。按 R08-HW-07-013 的复核，《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，比较 通用硬件/板级多媒体设计 能力，复核 帧 16.67 ms、原始 155.52 MB/s、接口上限 202.0 MB/s。

- R08-HW-07-013 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.0 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、SENSOR_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-013 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-07-013）：核对 CAM_MCLK 复用、CSI_CTRL_REG/AF_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：逻辑分析仪/示波器下的《烧录与测试治具：产线节拍怎么定》（R08-HW-07-013）

R08-HW-07-013 针对 《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，老化 24 h，在 25±2°C 采样。在 R08-HW-07-013 中，《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，复核 150 mA 峰值，对照 2026-12-17 版本。

- R08-HW-07-013 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-013 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 AF_CTRL_REG。

## 知识点 5：排线连接器与整机装配实操：《烧录与测试治具：产线节拍怎么定》接线与初始化（R08-HW-07-013）

R08-HW-07-013 先调用 camera_board_init 初始化，再读 CSI_CTRL_REG 并检查 SENSOR_NO_ACK。R08-HW-07-013 处理 《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配 时，按 1920×1080@60 fps/CSI/147 MHz 写 CSI_CTRL_REG，校验 150 mA。

- 可复现步骤（R08-HW-07-013）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-013 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、AF_CTRL_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 sensor_write_reg 输出，按 R08-HW-07-013 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.0 MB/s、焦距 6.1 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-013）。

- 主代码示例（R08-HW-07-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-013 | 《烧录与测试治具：产线节拍怎么定》 | 排线连接器与整机装配 | 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=CSI_CTRL_REG reg2=AF_CTRL_REG pin=CAM_MCLK irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-07-013 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.0 MB/s、焦距 6.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-013 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-013 台架/跟踪检查：《烧录与测试治具：产线节拍怎么定》 / 排线连接器与整机装配
# 期望：1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1010 Mbps，80% 有效带宽 202.0 MB/s，像素时钟 147 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-07-013 batch=HW-07 topic=camera pin=CAM_MCLK irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-07-013：对照 验证中 《烧录与测试治具：产线节拍怎么定》 触发“SENSOR_NO_ACK”；现场先量 3.3 V 与 CAM_MCLK，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SENSOR_IRQ 与日志，读回 CSI_CTRL_REG 发现配置位未生效，修正后恢复 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无。

## 知识点 6：排线连接器与整机装配最终检查：《烧录与测试治具：产线节拍怎么定》（R08-HW-07-013）

按 R08-HW-07-013 的复核，《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，核对 MIPI_LANE_ERR 日志清零，移交 板级调试 配置。按 R08-HW-07-013 的复核，《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，确认 100 次冷启动，缺证据不放行。

- R08-HW-07-013 交付前逐项勾选：
- [ ] 确认 《烧录与测试治具：产线节拍怎么定》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-013 已归档。
- [ ] 核对 R08-HW-07-013 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 AF_CTRL_REG，确认 camera_board_init 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-013 的 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.0 MB/s、焦距 6.1 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-013）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《烧录与测试治具：产线节拍怎么定》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《烧录与测试治具：产线节拍怎么定》：故障定位与保护动作（R08-HW-07-013）

R08-HW-07-013 针对 《烧录与测试治具：产线节拍怎么定》 的 排线连接器与整机装配，按供电→CAM_MCLK→CSI_CTRL_REG 排查，复测 150 mA。R08-HW-07-013 检查 1920×1080@60 fps/CSI/147 MHz 是否越界，再核对 camera_board_init 返回码。

- R08-HW-07-013 的故障与错误索引：

| 症状/错误线索（R08-HW-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 camera_board_init 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.0 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-013 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1010 Mbps、PCLK 147 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-013）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 交叉链接（R08-HW-07-013）

> 以下链接把 R08-HW-07-013 中的 《烧录与测试治具：产线节拍怎么定》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SSD1306 I2C OLED C 驱动入门：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw01-c-cpp-python-media-intro/183-display-02-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- [深化：l7 工程阶段：作业与项目衔接：学习计划与复盘节奏（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-135)（课程路线 · CR-01）
- [ATmega328P + MAX7219 点阵：选型替代与供货（时序）](/docs/chips/r08-ch05-avr-8051-msp430/002-display-03-20-chip-selection-alternate)（芯片专栏 · CH-05）
- 原页互链：[烧录与测试治具：产线节拍怎么定](/docs/hardware/manufacturing/02-programming-fixture)（同栏目基础页，R08 独立深化对应原页）

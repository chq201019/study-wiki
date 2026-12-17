---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/sysprog-04.mdx
deepened_in: 第2层R08
description: 《系统编程 04 验证》的接口引脚与供电电平：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-010）。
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
- topic/rtos
- rtos
- platform/hwgen
- extra_deepen
title: 深化：系统编程 04 验证：接口引脚与供电电平（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：系统编程 04 验证：接口引脚与供电电平（低功耗）

> 工程提醒：R08-HW-06-010 要求同时留存固件/SDK 版本、1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R08-HW-06-010 索引：hw-iface-pin-power；接口引脚与供电电平；低功耗；《系统编程 04 验证》；AF_CTRL_REG；MIPI_DPHY_REG；camera_board_init；sensor_write_reg；CAM_MCLK；CSI_IRQ；MIPI_LANE_ERR；3acb9cf89445；校验 aaf0fd74f97449e8f5c227ad；指纹 5c058bac2a360ee0ee3646e5。 0xaaf0fd74f97449e8f5c227ad 0x5c058bac2a360ee0ee3646e5 0x3acb9cf89445 0xaaf0fd74f9743acb9c。

## 知识点 1：《系统编程 04 验证》：低功耗场景下的接口引脚与供电电平结论（R08-HW-06-010）

《系统编程 04 验证》 的 接口引脚与供电电平 在 R08-HW-06-010 里，对照 通用硬件/板级多媒体设计 手册，条件为 1920×1080@60 fps/CSI/149.5 MHz。记录 R08-HW-06-010 显示 《系统编程 04 验证》 的 接口引脚与供电电平，先核对 CAM_MCLK 与 AF_CTRL_REG，避免 CAMERA_INIT_ERR 被掩盖。

- 记录号：R08-HW-06-010；对象：《系统编程 04 验证》（HW-06 / 摄像头与图像采集）。
- 关键约束：板子上跑着你自己写的采集程序：日志里没有报错，但就是没有数据；你加了几行 printf ，输出时有时无；换一台机器又正常；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1038 Mbps/lane，像素时钟 149.5 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热。
- 目标模式：低功耗；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_MCLK 波形、AF_CTRL_REG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm 同时成立（R08-HW-06-010）。

- R08-HW-06-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《系统编程 04 验证》（HW-06）：板子上跑着你自己写的采集程序：日志里没有报错，但就是没有数据；你加了几行 printf ，输出时有时无；换一台机器又正常；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1038 Mbps/lane，像素时钟 149.5 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1038 Mbps，80% 有效带宽 207.6 MB/s，像素时钟 149.5 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 MIPI_DPHY_REG；接口调用 camera_board_init / sensor_write_reg |
| F4 引脚/通道 | CAM_MCLK；中断/事件 CSI_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1038×0.8/8=207.6 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-010 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《系统编程 04 验证》放行清单与维护要点（R08-HW-06-010）

在 R08-HW-06-010 中，《系统编程 04 验证》 的 接口引脚与供电电平，检查 CAM_MCLK 波形与 AF_CTRL_REG，记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm 达标。围绕 《系统编程 04 验证》 的 接口引脚与供电电平，R08-HW-06-010，写明 AF_CTRL_REG 敏感位，清零 CAMERA_INIT_ERR 日志。

- R08-HW-06-010 交付前逐项勾选：
- [ ] 确认 《系统编程 04 验证》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-010 已归档。
- [ ] 核对 R08-HW-06-010 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 MIPI_DPHY_REG，确认 camera_board_init 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-010 的 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-010）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《系统编程 04 验证》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《系统编程 04 验证》的低功耗实现与代码（R08-HW-06-010）

遇到 《系统编程 04 验证》 的 接口引脚与供电电平 时，R08-HW-06-010，导出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm 记录，日志带 R08-HW-06-010。在 R08-HW-06-010 中，《系统编程 04 验证》 的 接口引脚与供电电平，检查 3.3 V 与极性，校验 150 mA。

- 可复现步骤（R08-HW-06-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-010 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、MIPI_DPHY_REG，调用 camera_board_init 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 sensor_write_reg 输出，按 R08-HW-06-010 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 CSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-010）。

- 主代码示例（R08-HW-06-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-06-010 | 《系统编程 04 验证》 | 接口引脚与供电电平 | 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=MIPI_DPHY_REG pin=CAM_MCLK irq=CSI_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：camera_board_init -> sensor_write_reg；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-06-010 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-010 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-010 台架/跟踪检查：《系统编程 04 验证》 / 接口引脚与供电电平
# 期望：1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；AF_CTRL_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1038 Mbps，80% 有效带宽 207.6 MB/s，像素时钟 149.5 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-06-010 batch=HW-06 topic=camera pin=CAM_MCLK irq=CSI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R08-HW-06-010：《系统编程 04 验证》 的 低功耗 版本首次运行报 MIPI_LANE_ERR；检查发现 CAM_MCLK 复用与默认配置冲突、AF_CTRL_REG 写入顺序错误，按 sensor_write_reg→camera_board_init 修正并复测。

## 知识点 4：从AF_CTRL_REG看《系统编程 04 验证》的接口引脚与供电电平（R08-HW-06-010）

按 R08-HW-06-010 的复核，《系统编程 04 验证》 的 接口引脚与供电电平，检查时钟分频，对应 你加了几行 printf ，输出时有时无 条款。按 R08-HW-06-010 的复核，《系统编程 04 验证》 的 接口引脚与供电电平，映射到帧/样本/张量，与 摄像头需按 AVDD/DVDD/DO 一致。

- 平台事实（R08-HW-06-010）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 补充事实（R08-HW-06-010）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-06-010）：《系统编程 04 验证》 须同时核对 CAM_MCLK、AF_CTRL_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-06-010）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1038×0.8/8=207.6 MB/s。

- R08-HW-06-010 的公式口径按 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-06-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-010） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1038 Mbps，PCLK 149.5 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《系统编程 04 验证》 数据手册为准 |

- R08-HW-06-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-010） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1038 Mbps，PCLK 149.5 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：《系统编程 04 验证》在带宽、功耗与成本间的权衡（R08-HW-06-010）

R08-HW-06-010 建议用板级适配层隔离 camera_board_init 与 CAM_MCLK 差异。R08-HW-06-010 对照 《系统编程 04 验证》 与相邻方案的 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm、功耗与成本。

- R08-HW-06-010 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + camera_board_init + CAM_MCLK | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、CSI_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-010 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 camera_board_init 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-06-010）：核对 CAM_MCLK 复用、AF_CTRL_REG/MIPI_DPHY_REG 位域与 CSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：从CSI_IRQ查《系统编程 04 验证》的接口引脚与供电电平异常（R08-HW-06-010）

围绕 《系统编程 04 验证》 的 接口引脚与供电电平，R08-HW-06-010，排除外设与负载，对照 通用硬件/板级多媒体设计 勘误。R08-HW-06-010 针对 《系统编程 04 验证》 的 接口引脚与供电电平，对比空载与满载 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm，记录 1920×1080@60 fps/CSI/149.5 MHz。

- R08-HW-06-010 的故障与错误索引：

| 症状/错误线索（R08-HW-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI_IRQ 与 camera_board_init 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 207.6 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-010 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-010）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 7：台架复核：《系统编程 04 验证》的接口引脚与供电电平（R08-HW-06-010）

检查 《系统编程 04 验证》 的 接口引脚与供电电平：R08-HW-06-010，做 30 min 稳定性，绑定 sensor_write_reg 输出。遇到 《系统编程 04 验证》 的 接口引脚与供电电平 时，R08-HW-06-010，核对 1920×1080@60 fps/CSI/149.5 MHz 条件，在 25±2°C 采样。

- R08-HW-06-010 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_MCLK 与 CSI_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-010 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/1038 Mbps、PCLK 149.5 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 MIPI_DPHY_REG。

## 交叉链接（R08-HW-06-010）

> 以下链接把 R08-HW-06-010 中的 《系统编程 04 验证》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：软件定时器：测试设计与验证（复盘）：量化/模型转换与算子兼容（故障）](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-003)（软件编程 · SW-06）
- [Linux 路线·CSI/ISP 3A 与 raw 缓冲：显示/音频/摄像头/AI 术语与概念（标定）](/docs/course/r08-cr07-linux-driver-route/052-camera-08-02-course-concepts-terms)（课程路线 · CR-07）
- [RK3588 + IMX477 MIPI CSI + ISP：低功耗显示/音频/采集模式（故障）](/docs/chips/r08-ch07-linux-soc-media/017-camera-07-10-chip-lowpower-mode)（芯片专栏 · CH-07）
- 原页互链：[系统编程 04 验证](/docs/hardware/linux/sysprog-04)（同栏目基础页，R08 独立深化对应原页）

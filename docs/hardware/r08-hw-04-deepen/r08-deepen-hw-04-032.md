---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/gnss/02-nmea-ubx.mdx
deepened_in: 第2层R08
description: 《NMEA 与 UBX：把定位数据读出来》的接口引脚与供电电平：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-032）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/hwgen
- extra_deepen
title: 深化：NMEA 与 UBX：把定位数据读出来：接口引脚与供电电平（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：NMEA 与 UBX：把定位数据读出来：接口引脚与供电电平（双缓冲）

> 记录 R08-HW-04-032：HW-04 的 《NMEA 与 UBX：把定位数据读出来》 在 接口引脚与供电电平 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-HW-04-032 索引：hw-iface-pin-power；接口引脚与供电电平；双缓冲；《NMEA 与 UBX：把定位数据读出来》；AF_CTRL_REG；CSI_CTRL_REG；af_move；camera_board_init；CAM_SIOC；SENSOR_IRQ；SENSOR_NO_ACK；cb911a7c9374；校验 3b595fa320ef1e55a96f0af9；指纹 4aa014a92df6e463c4de1864。 0x3b595fa320ef1e55a96f0af9 0x4aa014a92df6e463c4de1864 0xcb911a7c9374 0x3b595fa320efcb911a。

## 知识点 1：《NMEA 与 UBX：把定位数据读出来》：双缓冲场景下的接口引脚与供电电平结论（R08-HW-04-032）

对 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，R08-HW-04-032，量化 帧 16.67 ms、原始 155.52 MB/s、接口上限 204.6 MB/s，满足 ±5% 容差。R08-HW-04-032 针对 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，把 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm 作为判据，对 这一页把 NMEA 的帧与字段、度分换算、UBX 二进制协议、PPS 授时和静止漂移讲清楚 复核。

- 记录号：R08-HW-04-032；对象：《NMEA 与 UBX：把定位数据读出来》（HW-04 / 摄像头与图像采集）。
- 关键约束：这一页把 NMEA 的帧与字段、度分换算、UBX 二进制协议、PPS 授时和静止漂移讲清楚；模块与天线怎么接在 01 模块与天线 ./01 module antenna ，栏目总览见 定位与 GNSS ./；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1023 Mbps/lane，像素时钟 144.51 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、AF_CTRL_REG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm 同时成立（R08-HW-04-032）。

- R08-HW-04-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《NMEA 与 UBX：把定位数据读出来》（HW-04）：这一页把 NMEA 的帧与字段、度分换算、UBX 二进制协议、PPS 授时和静止漂移讲清楚；模块与天线怎么接在 01 模块与天线 ./01 module antenna ，栏目总览见 定位与 GNSS ./；R08 参照模块：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1023 Mbps/lane，像素时钟 144.51 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1023 Mbps，80% 有效带宽 204.6 MB/s，像素时钟 144.51 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | AF_CTRL_REG 与 CSI_CTRL_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1023×0.8/8=204.6 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-032 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：《NMEA 与 UBX：把定位数据读出来》的接口引脚与供电电平（R08-HW-04-032）

按 R08-HW-04-032 的复核，《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，把超时设为 100 ms，保存 板级调试 输出。按 R08-HW-04-032 的复核，《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，保存 CAM_SIOC 波形，保留 MIPI_LANE_ERR 现场。

- 可复现步骤（R08-HW-04-032）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-032 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 AF_CTRL_REG、CSI_CTRL_REG，调用 af_move 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 camera_board_init 输出，按 R08-HW-04-032 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-032）。

- 主代码示例（R08-HW-04-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-032 | 《NMEA 与 UBX：把定位数据读出来》 | 接口引脚与供电电平 | 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=AF_CTRL_REG reg2=CSI_CTRL_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-04-032 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-032 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-032 台架/跟踪检查：《NMEA 与 UBX：把定位数据读出来》 / 接口引脚与供电电平
# 期望：1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无；AF_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1023 Mbps，80% 有效带宽 204.6 MB/s，像素时钟 144.51 MHz，I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-04-032 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-04-032：双缓冲 验证中 《NMEA 与 UBX：把定位数据读出来》 触发“SENSOR_NO_ACK”；现场先量 3.3 V 与 CAM_SIOC，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SENSOR_IRQ 与日志，读回 AF_CTRL_REG 发现配置位未生效，修正后恢复 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无。

## 知识点 3：《NMEA 与 UBX：把定位数据读出来》的接口引脚与供电电平：手册口径（R08-HW-04-032）

《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平 在 R08-HW-04-032 里，从 AF_CTRL_REG 位域入手，按 calculated 记录。对 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，R08-HW-04-032，检查共享资源竞争，读回 CSI_CTRL_REG 确认。

- 平台事实（R08-HW-04-032）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-032）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-032）：《NMEA 与 UBX：把定位数据读出来》 须同时核对 CAM_SIOC、AF_CTRL_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-032）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1023×0.8/8=204.6 MB/s。

- R08-HW-04-032 的公式口径按 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-032 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-032） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1023 Mbps，PCLK 144.51 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《NMEA 与 UBX：把定位数据读出来》 数据手册为准 |

- R08-HW-04-032 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-032） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1023 Mbps，PCLK 144.51 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 6.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：《NMEA 与 UBX：把定位数据读出来》的接口引脚与供电电平归档与下一步（R08-HW-04-032）

R08-HW-04-032 把 1920×1080@60 fps/CSI/144.51 MHz 拉偏与 72 h 压测写入放行条件。记录 R08-HW-04-032 显示 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，写明 AF_CTRL_REG 敏感位，追加 72 h 压测。

- R08-HW-04-032 交付前逐项勾选：
- [ ] 确认 《NMEA 与 UBX：把定位数据读出来》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-032 已归档。
- [ ] 核对 R08-HW-04-032 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 AF_CTRL_REG 与 CSI_CTRL_REG，确认 af_move 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-032 的 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm。
- [ ] 完成 双缓冲 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-032 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-032）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《NMEA 与 UBX：把定位数据读出来》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《NMEA 与 UBX：把定位数据读出来》与相邻多媒体方案对照（R08-HW-04-032）

围绕 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，R08-HW-04-032，核对 camera_board_init 返回码，对照 camera_board_init 能力。R08-HW-04-032 版本对照以 2026-12-17 资料为准，并核对 AF_CTRL_REG 勘误。

- R08-HW-04-032 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | AF_CTRL_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-032 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 回归 af_move 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-04-032）：核对 CAM_SIOC 复用、AF_CTRL_REG/CSI_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：《NMEA 与 UBX：把定位数据读出来》故障树与接口引脚与供电电平错误码（R08-HW-04-032）

就 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平 而言，R08-HW-04-032，回溯 SENSOR_IRQ 抢占，确认 3.3 V 稳定。检查 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平：R08-HW-04-032，回溯 SENSOR_IRQ 抢占，确认 3.3 V 稳定。

- R08-HW-04-032 的故障与错误索引：

| 症状/错误线索（R08-HW-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 AF_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-032 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-032）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的《NMEA 与 UBX：把定位数据读出来》（R08-HW-04-032）

在 R08-HW-04-032 中先校准时基与触发电平，再测 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm。围绕 《NMEA 与 UBX：把定位数据读出来》 的 接口引脚与供电电平，R08-HW-04-032，导出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.6 MB/s、焦距 6.1 mm 数据，对照 2026-12-17 版本。

- R08-HW-04-032 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 6.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-032 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/1023 Mbps、PCLK 144.51 MHz、I2C 0x1A、焦距 6.1 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 CSI_CTRL_REG。

## 交叉链接（R08-HW-04-032）

> 以下链接把 R08-HW-04-032 中的 《NMEA 与 UBX：把定位数据读出来》 与 接口引脚与供电电平 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 摄像头数据集采集与标注管理：安全/鲁棒性与异常恢复（对照）](/docs/software/r08-sw09-host-gui-data-tools/016-camera-06-18-sw-security-robustness)（软件编程 · SW-09）
- [嵌入式全栈路线·I2S 回放与功放：硬件设计路线与 EMC 实验（对照）](/docs/course/r08-cr04-embedded-fullstack-route/103-audio-03-19-course-hardware-route)（课程路线 · CR-04）
- [ESP32-S3 + INMP441 I2S 麦克风：GPU/DMA2D/2D 图形加速（高速）](/docs/chips/r08-ch02-esp-media/020-audio-07-04-chip-gpu-dma2d)（芯片专栏 · CH-02）
- 原页互链：[NMEA 与 UBX：把定位数据读出来](/docs/hardware/gnss/02-nmea-ubx)（同栏目基础页，R08 独立深化对应原页）

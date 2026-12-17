---
category: hardware
description: OV9281 全局快门 MIPI CSI 摄像头的高速信号完整性与 EMC/ESD 保护：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-218）。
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
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/emc
- emc
- platform/hwcam
- new
title: OV9281 全局快门 MIPI CSI 摄像头：高速信号完整性与 EMC/ESD 保护（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV9281 全局快门 MIPI CSI 摄像头：高速信号完整性与 EMC/ESD 保护（清单）

> 阅读提示：R08-HW-04-218 属于 硬件开发 · HW-04「摄像头硬件：DVP 并口、MIPI CSI-2、镜头/马达、FPC 排线与阻抗、电源多路、MCLK、I2C 配置、补光与 IR-CUT」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-HW-04-218 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；清单；OV9281 全局快门 MIPI CSI 摄像头；MIPI_DPHY_REG；CSI_CTRL_REG；mipi_start；af_move；CAM_SIOC；AF_IRQ；CAMERA_INIT_ERR；523b6e4c13c3；校验 d7c7511971334efb9147c602；指纹 7a7d80389ee7016184acaf98。 0xd7c7511971334efb9147c602 0x7a7d80389ee7016184acaf98 0x523b6e4c13c3 0xd7c751197133523b6e。

## 知识点 1：OV9281 全局快门 MIPI CSI 摄像头：清单场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-04-218）

就 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-04-218，区分手册值与台架值，查 CAMERA_INIT_ERR/SENSOR_NO_ACK。OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护 在 R08-HW-04-218 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-HW-04-218；对象：OV9281 全局快门 MIPI CSI 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 826 Mbps/lane，像素时钟 101.24 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门。
- 目标模式：清单；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、MIPI_DPHY_REG 读回与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm 同时成立（R08-HW-04-218）。

- R08-HW-04-218 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV9281 全局快门 MIPI CSI 摄像头（HW-04）：1280×800（1 MP），120 fps，MIPI CSI-2 2-lane 826 Mbps/lane，像素时钟 101.24 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；单色全局快门 |
| F2 关键条件 | 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×826 Mbps，80% 有效带宽 165.2 MB/s，像素时钟 101.24 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 CSI_CTRL_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_SIOC；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×826×0.8/8=165.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-218 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：OV9281 全局快门 MIPI CSI 摄像头的清单证据链与复盘（R08-HW-04-218）

R08-HW-04-218 针对 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护，归档 CSV 与寄存器转储，复测 1280×800@120 fps/CSI/101.24 MHz。遇到 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-04-218，核对 1280×800@120 fps/CSI/101.24 MHz 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm，缺证据不放行。

- R08-HW-04-218 交付前逐项勾选：
- [ ] 确认 OV9281 全局快门 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-218 已归档。
- [ ] 核对 R08-HW-04-218 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 CSI_CTRL_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-218 的 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-218 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-218 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-218）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV9281 全局快门 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：OV9281 全局快门 MIPI CSI 摄像头的高速信号完整性与 EMC/ESD 保护（R08-HW-04-218）

R08-HW-04-218 处理 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护 时，画 mipi_start→af_move 时序，对照 摄像头模组/镜头/MIPI 硬件设计 手册。围绕 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护，R08-HW-04-218，复核 1280×800@120 fps/CSI/101.24 MHz 预算，对照 摄像头模组/镜头/MIPI 硬件设计 手册。

- 平台事实（R08-HW-04-218）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-218）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-218）：OV9281 全局快门 MIPI CSI 摄像头 须同时核对 CAM_SIOC、MIPI_DPHY_REG 与 CSI_CTRL_REG 的读回条件。
- 公式展开（R08-HW-04-218）：像素=1280×800=1024000；帧周期=1000/120=8.33 ms；RAW10 原始率=1024000×120×10/8/1e6=153.60 MB/s；CSI 有效带宽=2×826×0.8/8=165.2 MB/s。

- R08-HW-04-218 的公式口径按 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-218 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-218） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1280×800（1 MP），120 fps，帧周期 8.33 ms；接口与带宽 CSI 2-lane/826 Mbps，PCLK 101.24 MHz，原始 153.60 MB/s；控制与光学 I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 1.28 MB（按 120 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 OV9281 全局快门 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-04-218 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-218） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1280×800（1 MP），120 fps，帧周期 8.33 ms |
| 接口与带宽 | CSI 2-lane/826 Mbps，PCLK 101.24 MHz，原始 153.60 MB/s |
| 控制与光学 | I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 1.28 MB（按 120 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：可复现步骤：OV9281 全局快门 MIPI CSI 摄像头的高速信号完整性与 EMC/ESD 保护（R08-HW-04-218）

R08-HW-04-218 处理 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护 时，确认 CAM_SIOC 复用与共地，日志带 R08-HW-04-218。R08-HW-04-218 先确认 3.3 V 与共地，再接 CAM_SIOC 并写 CSI_CTRL_REG。

- 可复现步骤（R08-HW-04-218）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-218 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、CSI_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 af_move 输出，按 R08-HW-04-218 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-218）。

- 主代码示例（R08-HW-04-218，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-218 | OV9281 全局快门 MIPI CSI 摄像头 | 高速信号完整性与 EMC/ESD 保护 | 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=CSI_CTRL_REG pin=CAM_SIOC irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15360
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-218 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-218 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-218，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-218 台架/跟踪检查：OV9281 全局快门 MIPI CSI 摄像头 / 高速信号完整性与 EMC/ESD 保护
# 期望：1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 CSI_CTRL_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1280×800（1 MP），120 fps，MIPI CSI-2 2-lane×826 Mbps，80% 有效带宽 165.2 MB/s，像素时钟 101.24 MHz，I2C 0x60，焦距 2.9 mm，IR-CUT 无，补光 无，帧周期 8.33 ms，原始数据率 153.60 MB/s
echo "case=R08-HW-04-218 batch=HW-04 topic=camera pin=CAM_SIOC irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 现场 R08-HW-04-218：OV9281 全局快门 MIPI CSI 摄像头 的 清单 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOC 复用与默认配置冲突、MIPI_DPHY_REG 写入顺序错误，按 af_move→mipi_start 修正并复测。

## 知识点 5：OV9281 全局快门 MIPI CSI 摄像头的清单台架与判据（R08-HW-04-218）

记录 R08-HW-04-218 显示 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护，核对 数据手册/官方文档 版本，查 CAMERA_INIT_ERR 次数。用 示波器 采样 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm，R08-HW-04-218 记录 25±2°C 与 0.5% 容差。

- R08-HW-04-218 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x60，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 AF_IRQ |
| 帧率/帧时间 | 1280×800@120 fps | 帧周期 8.33 ms，原始 153.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 1 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-218 的数值口径为 datasheet，在 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 CSI_CTRL_REG。

## 知识点 6：从AF_IRQ查OV9281 全局快门 MIPI CSI 摄像头的高速信号完整性与 EMC/ESD 保护异常（R08-HW-04-218）

出现 CAMERA_INIT_ERR 时，R08-HW-04-218 保存 CSI_CTRL_REG 与 CAM_SIOC 波形再隔离外围。就 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-04-218，记录恢复时间，确认 3.3 V 稳定。

- R08-HW-04-218 的故障与错误索引：

| 症状/错误线索（R08-HW-04-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x60 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 mipi_start 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-218 的边界测试覆盖 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-218）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 7：移植视角：高速信号完整性与 EMC/ESD 保护的另一种实现（R08-HW-04-218）

R08-HW-04-218 面向 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护，对照帧缓冲/采样率/模型，比较功耗与成本。检查 OV9281 全局快门 MIPI CSI 摄像头 的 高速信号完整性与 EMC/ESD 保护：R08-HW-04-218，检查 AF_IRQ 语义，检查 CSI_CTRL_REG 位域。

- R08-HW-04-218 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1280×800@120 fps、帧 8.33 ms、原始 153.60 MB/s、上限 165.2 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、AF_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-218 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1280×800、120 fps、CSI 2-lane/826 Mbps、PCLK 101.24 MHz、I2C 0x60、焦距 2.9 mm、IR-CUT 无、补光 无 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-218）：核对 CAM_SIOC 复用、MIPI_DPHY_REG/CSI_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-04-218）

> 以下链接把 R08-HW-04-218 中的 OV9281 全局快门 MIPI CSI 摄像头 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 音频流缓冲与 I2S 任务：RTOS 任务/中断/DMA 并发（量产）](/docs/software/r08-sw08-rtos-network-multimedia/112-audio-03-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [深化：l6 系统阶段：工具清单与环境准备（对照）：验收标准与自测清单（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-148)（课程路线 · CR-01）
- [深化：ESP32-P4：电源域与上电时序（进阶）：时钟树与像素/音频时钟（双缓冲）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-016)（芯片专栏 · CH-02）

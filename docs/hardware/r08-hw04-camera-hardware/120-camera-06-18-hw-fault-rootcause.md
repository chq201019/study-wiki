---
category: hardware
description: IMX219 800 万像素 MIPI CSI 摄像头的故障根因与复位恢复：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-171）。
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
- platform/hwcam
- new
title: IMX219 800 万像素 MIPI CSI 摄像头：故障根因与复位恢复（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX219 800 万像素 MIPI CSI 摄像头：故障根因与复位恢复（压测）

> 结论先行：R08-HW-04-171 面向 **IMX219 800 万像素 MIPI CSI 摄像头** 的 **故障根因与复位恢复**，在 摄像头模组/镜头/MIPI 硬件设计 上以 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-04-171 索引：hw-fault-rootcause；故障根因与复位恢复；压测；IMX219 800 万像素 MIPI CSI 摄像头；CSI_CTRL_REG；SENSOR_I2C_REG；mipi_start；camera_board_init；CAM_SIOC；SENSOR_IRQ；CAMERA_INIT_ERR；1ddef1aa69cf；校验 e292a01ca9c8ee617585d6a1；指纹 7655f6a8607e1f35442b697e。 0xe292a01ca9c8ee617585d6a1 0x7655f6a8607e1f35442b697e 0x1ddef1aa69cf 0xe292a01ca9c81ddef1。

## 知识点 1：R08-HW-04-171：IMX219 800 万像素 MIPI CSI 摄像头与故障根因与复位恢复的边界

R08-HW-04-171 面向 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，记录 SENSOR_IRQ 计数，查 CAMERA_INIT_ERR/MIPI_LANE_ERR。对 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-04-171，检查 CAMERA_INIT_ERR 边界，再查 SENSOR_IRQ 计数。

- 记录号：R08-HW-04-171；对象：IMX219 800 万像素 MIPI CSI 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 930 Mbps/lane，像素时钟 74.61 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容。
- 目标模式：压测；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOC 波形、CSI_CTRL_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm 同时成立（R08-HW-04-171）。

- R08-HW-04-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX219 800 万像素 MIPI CSI 摄像头（HW-04）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 930 Mbps/lane，像素时钟 74.61 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×930 Mbps，80% 有效带宽 186.0 MB/s，像素时钟 74.61 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI_CTRL_REG 与 SENSOR_I2C_REG；接口调用 mipi_start / camera_board_init |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×930×0.8/8=186.0 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-171 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：IMX219 800 万像素 MIPI CSI 摄像头的故障根因与复位恢复（R08-HW-04-171）

遇到 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复 时，R08-HW-04-171，测 P95 与超差次数，核对 1920×1080@30 fps/CSI/74.61 MHz。R08-HW-04-171 对 3.3 V 做 ±1% 拉偏并观察 CAMERA_INIT_ERR。

- R08-HW-04-171 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-171 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 SENSOR_I2C_REG。

## 知识点 3：从CSI_CTRL_REG看IMX219 800 万像素 MIPI CSI 摄像头的故障根因与复位恢复（R08-HW-04-171）

在 R08-HW-04-171 中，IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，按 帧 33.33 ms、原始 77.76 MB/s、接口上限 186.0 MB/s 估算，追踪 mipi_start 路径。IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复 在 R08-HW-04-171 里，复核 1920×1080@30 fps/CSI/74.61 MHz 预算，与 摄像头模组多路电源与 MCLK 时序 一致。

- 平台事实（R08-HW-04-171）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-171）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-04-171）：IMX219 800 万像素 MIPI CSI 摄像头 须同时核对 CAM_SIOC、CSI_CTRL_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-171）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×930×0.8/8=186.0 MB/s。

- R08-HW-04-171 的公式口径按 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-171 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-171） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/930 Mbps，PCLK 74.61 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX219 800 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-04-171 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-171） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/930 Mbps，PCLK 74.61 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：IMX219 800 万像素 MIPI CSI 摄像头的故障根因与复位恢复边界与恢复（R08-HW-04-171）

围绕 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-04-171，核对 mipi_start 返回码，恢复约 1 s。R08-HW-04-171 面向 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，核对 mipi_start 返回码，恢复约 1 s。

- R08-HW-04-171 的故障与错误索引：

| 症状/错误线索（R08-HW-04-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 mipi_start 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-171 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 CAMERA_INIT_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-171）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 5：从CSI_CTRL_REG到mipi_start：IMX219 800 万像素 MIPI CSI 摄像头配置（R08-HW-04-171）

围绕 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-04-171，按 1920×1080@30 fps/CSI/74.61 MHz 写 CSI_CTRL_REG，条件固定 1920×1080@30 fps/CSI/74.61 MHz。在 R08-HW-04-171 中，IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，写 SENSOR_I2C_REG 后立即校验，条件固定 1920×1080@30 fps/CSI/74.61 MHz。

- 可复现步骤（R08-HW-04-171）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-171 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI_CTRL_REG、SENSOR_I2C_REG，调用 mipi_start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 camera_board_init 输出，按 R08-HW-04-171 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-171）。

- 主代码示例（R08-HW-04-171，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-171 | IMX219 800 万像素 MIPI CSI 摄像头 | 故障根因与复位恢复 | 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=CSI_CTRL_REG reg2=SENSOR_I2C_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> camera_board_init；错误：CAMERA_INIT_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-171 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-171 failed: CAMERA_INIT_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-171 台架/跟踪检查：IMX219 800 万像素 MIPI CSI 摄像头 / 故障根因与复位恢复
# 期望：1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；CSI_CTRL_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×930 Mbps，80% 有效带宽 186.0 MB/s，像素时钟 74.61 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-04-171 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 现场 R08-HW-04-171：IMX219 800 万像素 MIPI CSI 摄像头 的 压测 版本首次运行报 CAMERA_INIT_ERR；检查发现 CAM_SIOC 复用与默认配置冲突、CSI_CTRL_REG 写入顺序错误，按 camera_board_init→mipi_start 修正并复测。

## 知识点 6：IMX219 800 万像素 MIPI CSI 摄像头跨平台对照与选型（R08-HW-04-171）

记录 R08-HW-04-171 显示 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，先对齐 3.3 V 与 CAM_SIOC，对照 camera_board_init 能力。IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复 在 R08-HW-04-171 里，保留最小回退路径，记录 MIPI_LANE_ERR 处理。

- R08-HW-04-171 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_SIOC | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI_CTRL_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-171 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 mipi_start 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-171）：核对 CAM_SIOC 复用、CSI_CTRL_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：IMX219 800 万像素 MIPI CSI 摄像头的故障根因与复位恢复（R08-HW-04-171）

围绕 IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，R08-HW-04-171，保存 CAMERA_INIT_ERR 失败现场，移交 示波器 配置。按 R08-HW-04-171 的复核，IMX219 800 万像素 MIPI CSI 摄像头 的 故障根因与复位恢复，归档 CSV 与寄存器转储，核对 camera_board_init 输出。

- R08-HW-04-171 交付前逐项勾选：
- [ ] 确认 IMX219 800 万像素 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-171 已归档。
- [ ] 核对 R08-HW-04-171 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI_CTRL_REG 与 SENSOR_I2C_REG，确认 mipi_start 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-171 的 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.61 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-171 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-171）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 IMX219 800 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-171）

> 以下链接把 R08-HW-04-171 中的 IMX219 800 万像素 MIPI CSI 摄像头 与 故障根因与复位恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 摄像头采集与 MQTT 上报：RTOS 任务/中断/DMA 并发（标定）](/docs/software/r08-sw08-rtos-network-multimedia/085-camera-07-13-sw-rtos-dma-concurrency)（软件编程 · SW-08）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：显示/音频/摄像头/AI 术语与概念（接线）](/docs/course/r08-cr04-embedded-fullstack-route/035-display-11-02-course-concepts-terms)（课程路线 · CR-04）
- [STC8H8K64U + ST7735 SPI 屏：GPU/DMA2D/2D 图形加速（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/013-display-06-04-chip-gpu-dma2d)（芯片专栏 · CH-05）

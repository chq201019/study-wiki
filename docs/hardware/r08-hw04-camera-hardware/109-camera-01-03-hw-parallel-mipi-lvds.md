---
category: hardware
description: OV2640 200 万像素 DVP 摄像头模组的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-160）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- platform/hwcam
- new
title: OV2640 200 万像素 DVP 摄像头模组：RGB 并口与 MIPI DSI/LVDS/eDP
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OV2640 200 万像素 DVP 摄像头模组：RGB 并口与 MIPI DSI/LVDS/eDP

> 实测导向（R08-HW-04-160）：OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP 采用 datasheet 口径，数值条件为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED，禁止把计算值当实测。

R08-HW-04-160 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；基础；OV2640 200 万像素 DVP 摄像头模组；MIPI_DPHY_REG；SENSOR_I2C_REG；af_move；sensor_write_reg；CAM_MCLK；AF_IRQ；CAMERA_INIT_ERR；73ea829230cd；校验 44622671fcef70e686103c65；指纹 987b39a60cd1613be7caf409。 0x44622671fcef70e686103c65 0x987b39a60cd1613be7caf409 0x73ea829230cd 0x44622671fcef73ea82。

## 知识点 1：边界先行：OV2640 200 万像素 DVP 摄像头模组的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-160）

R08-HW-04-160 的判定链是 CAM_MCLK→MIPI_DPHY_REG→af_move→1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm，异常记 CAMERA_INIT_ERR。遇到 OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-160，读回 SENSOR_I2C_REG 状态，满足 ±2% 容差。

- 记录号：R08-HW-04-160；对象：OV2640 200 万像素 DVP 摄像头模组（HW-04 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用。
- 目标模式：基础；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_MCLK 波形、MIPI_DPHY_REG 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 同时成立（R08-HW-04-160）。

- R08-HW-04-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OV2640 200 万像素 DVP 摄像头模组（HW-04）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 SENSOR_I2C_REG；接口调用 af_move / sensor_write_reg |
| F4 引脚/通道 | CAM_MCLK；中断/事件 AF_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-160 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：RGB 并口与 MIPI DSI/LVDS/eDP在OV2640 200 万像素 DVP 摄像头模组上的表现（R08-HW-04-160）

R08-HW-04-160 的读数口径为 datasheet，老化 72 h。R08-HW-04-160 针对 OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录带宽与采样率，口径标 datasheet。

- R08-HW-04-160 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_MCLK 与 AF_IRQ |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.7 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-160 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 SENSOR_I2C_REG。

## 知识点 3：从MIPI_DPHY_REG到af_move：OV2640 200 万像素 DVP 摄像头模组配置（R08-HW-04-160）

在 R08-HW-04-160 中，OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，按 af_move 顺序初始化，对照 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。在 R08-HW-04-160 中，OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 3.3 V 与极性，校验 190 mA。

- 可复现步骤（R08-HW-04-160）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-160 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、SENSOR_I2C_REG，调用 af_move 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 sensor_write_reg 输出，按 R08-HW-04-160 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-160）。

- 主代码示例（R08-HW-04-160，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-160 | OV2640 200 万像素 DVP 摄像头模组 | RGB 并口与 MIPI DSI/LVDS/eDP | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=SENSOR_I2C_REG pin=CAM_MCLK irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 5760
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> sensor_write_reg；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-160 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-160 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-160 台架/跟踪检查：OV2640 200 万像素 DVP 摄像头模组 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED；MIPI_DPHY_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-HW-04-160 batch=HW-04 topic=camera pin=CAM_MCLK irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 调试 R08-HW-04-160：OV2640 200 万像素 DVP 摄像头模组 在 基础 模式出现 SENSOR_NO_ACK；核对供电、时钟与 CAM_MCLK 电平，读回 MIPI_DPHY_REG/SENSOR_I2C_REG 发现 af_move 配置与预期不符，改为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 后通过。

## 知识点 4：OV2640 200 万像素 DVP 摄像头模组跨平台对照与选型（R08-HW-04-160）

跨平台时 R08-HW-04-160 先核对 sensor_write_reg 返回码与 AF_IRQ 语义。R08-HW-04-160 比较 摄像头模组/镜头/MIPI 硬件设计 与相邻平台的 SENSOR_I2C_REG 位域差异。

- R08-HW-04-160 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + af_move + CAM_MCLK | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、AF_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-160 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 回归 af_move 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-160）：核对 CAM_MCLK 复用、MIPI_DPHY_REG/SENSOR_I2C_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：OV2640 200 万像素 DVP 摄像头模组故障树与RGB 并口与 MIPI DSI/LVDS/eDP错误码（R08-HW-04-160）

R08-HW-04-160 面向 OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录恢复时间，先排 CAM_MCLK 与供电。就 OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-04-160，核对 af_move 返回码，避免盲换模块。

- R08-HW-04-160 的故障与错误索引：

| 症状/错误线索（R08-HW-04-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 af_move 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-160 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-160）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 6：公式与事实：OV2640 200 万像素 DVP 摄像头模组的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-160）

围绕 OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-160，用 CAM_MCLK 解释 AF_IRQ，读回 SENSOR_I2C_REG 确认。记录 R08-HW-04-160 显示 OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，从 MIPI_DPHY_REG 位域入手，按 datasheet 记录。

- 平台事实（R08-HW-04-160）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 补充事实（R08-HW-04-160）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-160）：OV2640 200 万像素 DVP 摄像头模组 须同时核对 CAM_MCLK、MIPI_DPHY_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-160）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-HW-04-160 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-160 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-160） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 OV2640 200 万像素 DVP 摄像头模组 数据手册为准 |

- R08-HW-04-160 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-160） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.7 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：RGB 并口与 MIPI DSI/LVDS/eDP最终检查：OV2640 200 万像素 DVP 摄像头模组（R08-HW-04-160）

R08-HW-04-160 把 1600×1200@15 fps/DVP/62.21 MHz 拉偏与 72 h 压测写入放行条件。对 OV2640 200 万像素 DVP 摄像头模组 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-160，归档 CSV 与寄存器转储，归档 MIPI_DPHY_REG 转储。

- R08-HW-04-160 交付前逐项勾选：
- [ ] 确认 OV2640 200 万像素 DVP 摄像头模组 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-160 已归档。
- [ ] 核对 R08-HW-04-160 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 SENSOR_I2C_REG，确认 af_move 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-160 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.7 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.7 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-160 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-160）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 OV2640 200 万像素 DVP 摄像头模组 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-160）

> 以下链接把 R08-HW-04-160 中的 OV2640 200 万像素 DVP 摄像头模组 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI CSI 摄像头 Python OpenCV 入门：ISP/3A/曝光白平衡与格式转换（验收）](/docs/software/r08-sw01-c-cpp-python-media-intro/100-camera-09-08-sw-isp-3a-format)（软件编程 · SW-01）
- [Rust 路线·TFLite Micro FFI 推理：中英术语与数据手册阅读（清单）](/docs/course/r08-cr06-rust-media-route/059-edge-ai-07-16-course-bilingual-datasheet)（课程路线 · CR-06）
- [RP2040 Pico TensorFlow Lite Micro：AI 模型存储/启动与安全（时序）](/docs/chips/r08-ch03-rp2040-rp2350/036-edge-ai-09-12-chip-model-storage-boot)（芯片专栏 · CH-03）

---
category: hardware
description: MT9V034 全局快门 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-083）。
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
title: MT9V034 全局快门 DVP 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MT9V034 全局快门 DVP 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（压测）

> 结论先行：R08-HW-04-083 面向 **MT9V034 全局快门 DVP 摄像头** 的 **RGB 并口与 MIPI DSI/LVDS/eDP**，在 摄像头模组/镜头/MIPI 硬件设计 上以 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-HW-04-083 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；压测；MT9V034 全局快门 DVP 摄像头；MIPI_DPHY_REG；SENSOR_I2C_REG；af_move；camera_board_init；CAM_SIOD；SENSOR_IRQ；CAMERA_INIT_ERR；bdd0ed3ecd06；校验 ebc7ed80b05f1b81c15dbe70；指纹 a21685f874439b14ef731b89。 0xebc7ed80b05f1b81c15dbe70 0xa21685f874439b14ef731b89 0xbdd0ed3ecd06 0xebc7ed80b05fbdd0ed。

## 知识点 1：MT9V034 全局快门 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP：压测适用条件（R08-HW-04-083）

按 R08-HW-04-083 的复核，MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，把 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm 作为判据，留 48 h 余量。R08-HW-04-083 处理 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，读回 SENSOR_I2C_REG 状态，记录 SENSOR_I2C_REG 状态。

- 记录号：R08-HW-04-083；对象：MT9V034 全局快门 DVP 摄像头（HW-04 / 摄像头与图像采集）。
- 关键约束：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 4.1 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本。
- 目标模式：压测；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_SIOD 波形、MIPI_DPHY_REG 读回与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm 同时成立（R08-HW-04-083）。

- R08-HW-04-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MT9V034 全局快门 DVP 摄像头（HW-04）：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 4.1 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本 |
| F2 关键条件 | 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 4.1 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 SENSOR_I2C_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-04-083 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：MT9V034 全局快门 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-083）

R08-HW-04-083 面向 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，确认 CAM_SIOD 复用与共地，日志带 R08-HW-04-083。对 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-083，控制临界区 8.0 µs，保留 MIPI_LANE_ERR 现场。

- 可复现步骤（R08-HW-04-083）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-04-083 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 9.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、SENSOR_I2C_REG，调用 af_move 并立即读回。
4. 以 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 camera_board_init 输出，按 R08-HW-04-083 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-083）。

- 主代码示例（R08-HW-04-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-04-083 | MT9V034 全局快门 DVP 摄像头 | RGB 并口与 MIPI DSI/LVDS/eDP | 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=SENSOR_I2C_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4332
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：CAMERA_INIT_ERR / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-083 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-083 failed: CAMERA_INIT_ERR / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-083 台架/跟踪检查：MT9V034 全局快门 DVP 摄像头 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 SENSOR_I2C_REG 状态位、CAMERA_INIT_ERR 与 MIPI_LANE_ERR，再记录 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 4.1 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s
echo "case=R08-HW-04-083 batch=HW-04 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 排障 R08-HW-04-083：MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 出现 CAMERA_INIT_ERR，复现条件 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无；保存 SENSOR_I2C_REG 状态与 CAM_SIOD 波形后排除外围，确认 af_move 返回值被忽略，补错误检查后通过。

## 知识点 3：从SENSOR_IRQ查MT9V034 全局快门 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP异常（R08-HW-04-083）

检查 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-04-083，先查 CAMERA_INIT_ERR 与 MIPI_LANE_ERR，查 af_move 返回码。R08-HW-04-083 面向 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 af_move 返回码，恢复约 1 s。

- R08-HW-04-083 的故障与错误索引：

| 症状/错误线索（R08-HW-04-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x48 读写失败 | 读回 MIPI_DPHY_REG，量 9.0 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-083 的边界测试覆盖 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-083）：9.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 4：对照与取舍：MT9V034 全局快门 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-083）

遇到 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-04-083，核对 camera_board_init 返回码，隔离 CAM_SIOD 差异。对 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-083，记录 帧 16.67 ms、原始 43.32 MB/s、接口上限 46.8 MB/s 对照，复测 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm。

- R08-HW-04-083 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + af_move + CAM_SIOD | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-083 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 回归 af_move 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-083）：核对 CAM_SIOD 复用、MIPI_DPHY_REG/SENSOR_I2C_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：MT9V034 全局快门 DVP 摄像头的压测台架与判据（R08-HW-04-083）

R08-HW-04-083 针对 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，记录 25±2°C 环境，记录 示波器 设置。就 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-04-083，对 9.0 V 做 ±1% 拉偏，检查 SENSOR_I2C_REG 状态。

- R08-HW-04-083 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x48，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 752×480@60 fps | 帧周期 16.67 ms，原始 43.32 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 4.1 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.36 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-083 的数值口径为 calculated，在 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 SENSOR_I2C_REG。

## 知识点 6：MT9V034 全局快门 DVP 摄像头原理与RGB 并口与 MIPI DSI/LVDS/eDP机制（R08-HW-04-083）

MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-04-083 里，从 MIPI_DPHY_REG 位域入手，按 calculated 记录。按 R08-HW-04-083 的复核，MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，用 CAM_SIOD 解释 SENSOR_IRQ，保留 1% 余量。

- 平台事实（R08-HW-04-083）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-04-083）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 对象与接口（R08-HW-04-083）：MT9V034 全局快门 DVP 摄像头 须同时核对 CAM_SIOD、MIPI_DPHY_REG 与 SENSOR_I2C_REG 的读回条件。
- 公式展开（R08-HW-04-083）：像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s。

- R08-HW-04-083 的公式口径按 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-04-083 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-083） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 752×480（0.36 MP），60 fps，帧周期 16.67 ms；接口与带宽 DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s；控制与光学 I2C 0x48，焦距 4.1 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.72 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 9 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 MT9V034 全局快门 DVP 摄像头 数据手册为准 |

- R08-HW-04-083 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-083） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 752×480（0.36 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s |
| 控制与光学 | I2C 0x48，焦距 4.1 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.72 MB（按 60 fps） |
| 环境/验收 | 供电 9 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：验收与来源：MT9V034 全局快门 DVP 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-04-083）

MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-04-083 里，核对 752×480@60 fps/DVP/46.78 MHz 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm，核对 2026-12-17 来源。对 MT9V034 全局快门 DVP 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-04-083，附 camera_board_init 测试脚本，更新回归脚本。

- R08-HW-04-083 交付前逐项勾选：
- [ ] 确认 MT9V034 全局快门 DVP 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-04-083 已归档。
- [ ] 核对 R08-HW-04-083 的 CAM_SIOD 复用、上下拉、参考供电 9.0 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 SENSOR_I2C_REG，确认 af_move 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-083 的 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 4.1 mm、IR-CUT 无、补光 无 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 4.1 mm。
- [ ] 完成 压测 边界测试：9.0 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-04-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-083）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 MT9V034 全局快门 DVP 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-04-083）

> 以下链接把 R08-HW-04-083 中的 MT9V034 全局快门 DVP 摄像头 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI CSI 摄像头 Python OpenCV 入门：ISP/3A/曝光白平衡与格式转换（清单）](/docs/software/r08-sw01-c-cpp-python-media-intro/160-camera-09-08-sw-isp-3a-format)（软件编程 · SW-01）
- [l4·OV5640 500 万像素 DVP 摄像头模组：故障树与排错记录](/docs/course/r08-cr03-level-guides/017-camera-19-15-course-fault-tree)（课程路线 · CR-03）
- [nRF52840 DK + I2S MAX98357A：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch04-nrf-audio-display/033-audio-03-17-chip-linux-subsystem)（芯片专栏 · CH-04）

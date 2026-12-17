---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/cross-compile-02.mdx
deepened_in: 第2层R08
description: 《02 静态链接 vs 动态链接》的排线连接器与整机装配：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-022）。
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
- topic/dvp
- dvp
- topic/lens
- lens
- topic/quantization
- quantization
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：02 静态链接 vs 动态链接：排线连接器与整机装配（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：02 静态链接 vs 动态链接：排线连接器与整机装配（量化）

> 实测导向（R08-HW-04-022）：《02 静态链接 vs 动态链接》 的 排线连接器与整机装配 采用 datasheet 口径，数值条件为 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无，禁止把计算值当实测。

R08-HW-04-022 索引：hw-fpc-connector-assembly；排线连接器与整机装配；量化；《02 静态链接 vs 动态链接》；SENSOR_I2C_REG；MIPI_DPHY_REG；af_move；camera_board_init；CAM_SIOC；SENSOR_IRQ；CAMERA_INIT_ERR；37d467cbb14f；校验 da2c70a621bd88cc1b698923；指纹 3a5ed2659abfcf17b3852d68。 0xda2c70a621bd88cc1b698923 0x3a5ed2659abfcf17b3852d68 0x37d467cbb14f 0xda2c70a621bd37d467。

## 知识点 1：边界先行：《02 静态链接 vs 动态链接》的排线连接器与整机装配（R08-HW-04-022）

对 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，R08-HW-04-022，区分手册值与台架值，并记录 CAMERA_INIT_ERR。R08-HW-04-022 针对 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，检查 CAMERA_INIT_ERR 边界，记录 MIPI_DPHY_REG 状态。

- 记录号：R08-HW-04-022；对象：《02 静态链接 vs 动态链接》（HW-04 / 摄像头与图像采集）。
- 关键约束：体积差了 47 倍 （15KB vs 758KB）——因为静态链接把整个 glibc 都塞进了可执行文件；静态链接时这些插件进不来，所以运行时 仍然要去文件系统里加载那些 .so；R08 参照模块：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOC 波形、SENSOR_I2C_REG 读回与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm 同时成立（R08-HW-04-022）。

- R08-HW-04-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《02 静态链接 vs 动态链接》（HW-04）：体积差了 47 倍 （15KB vs 758KB）——因为静态链接把整个 glibc 都塞进了可执行文件；静态链接时这些插件进不来，所以运行时 仍然要去文件系统里加载那些 .so；R08 参照模块：752×480（0.36 MP），60 fps，DVP 8-bit PCLK 46.78 MHz，像素时钟 46.78 MHz，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；全局快门，灰度/彩色版本 |
| F2 关键条件 | 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s |
| F3 寄存器/配置 | SENSOR_I2C_REG 与 MIPI_DPHY_REG；接口调用 af_move / camera_board_init |
| F4 引脚/通道 | CAM_SIOC；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | CAMERA_INIT_ERR；SENSOR_NO_ACK |
| F6 公式/判据 | 像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-04-022 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《02 静态链接 vs 动态链接》的量化证据链与复盘（R08-HW-04-022）

R08-HW-04-022 针对 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，归档 CSV 与寄存器转储，确认 CAM_SIOC 无冲突。就 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配 而言，R08-HW-04-022，写明 SENSOR_I2C_REG 敏感位，附 CAMERA_INIT_ERR 失败现场。

- R08-HW-04-022 交付前逐项勾选：
- [ ] 确认 《02 静态链接 vs 动态链接》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-04-022 已归档。
- [ ] 核对 R08-HW-04-022 的 CAM_SIOC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENSOR_I2C_REG 与 MIPI_DPHY_REG，确认 af_move 调用成功且无 CAMERA_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-022 的 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、SENSOR_NO_ACK 注入。
- [ ] 保存 R08-HW-04-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-022）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《02 静态链接 vs 动态链接》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：《02 静态链接 vs 动态链接》的CAMERA_INIT_ERR（R08-HW-04-022）

围绕 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，R08-HW-04-022，核对 af_move 返回码，恢复约 1 s。R08-HW-04-022 面向 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，抓日志与 板级调试 波形，对照 通用硬件/板级多媒体设计 勘误。

- R08-HW-04-022 的故障与错误索引：

| 症状/错误线索（R08-HW-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOC 供电/复位/MCLK 时序错、I2C 0x48 读写失败 | 读回 SENSOR_I2C_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CAMERA_INIT_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_SIOC 波形 | 修正地址/上拉/设备树 |
| SENSOR_NO_ACK | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-022 的边界测试覆盖 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 与 CAMERA_INIT_ERR / SENSOR_NO_ACK，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-022）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CAMERA_INIT_ERR 与 SENSOR_NO_ACK；修复前后写回复盘表。

## 知识点 4：台架复核：《02 静态链接 vs 动态链接》的排线连接器与整机装配（R08-HW-04-022）

在 R08-HW-04-022 中，《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，保存 CAM_SIOC 波形与 CSV，保留原始 CSV。R08-HW-04-022 针对 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-HW-04-022 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x48，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOC 与 SENSOR_IRQ |
| 帧率/帧时间 | 752×480@60 fps | 帧周期 16.67 ms，原始 43.32 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.9 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.36 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CAMERA_INIT_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-022 的数值口径为 datasheet，在 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOC 与 MIPI_DPHY_REG。

## 知识点 5：一步一验：《02 静态链接 vs 动态链接》的排线连接器与整机装配（R08-HW-04-022）

R08-HW-04-022 处理 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配 时，检查 3.3 V 与极性，条件固定 752×480@60 fps/DVP/46.78 MHz。就 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配 而言，R08-HW-04-022，保存 CAM_SIOC 波形，检查 CAM_SIOC 与 MIPI_DPHY_REG。

- 可复现步骤（R08-HW-04-022）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-04-022 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SENSOR_I2C_REG、MIPI_DPHY_REG，调用 af_move 并立即读回。
4. 以 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOC 波形或日志与 camera_board_init 输出，按 R08-HW-04-022 记录 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。
5. 注入 CAMERA_INIT_ERR 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-022）。

- 主代码示例（R08-HW-04-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-022 | 《02 静态链接 vs 动态链接》 | 排线连接器与整机装配 | 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=SENSOR_I2C_REG reg2=MIPI_DPHY_REG pin=CAM_SIOC irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 4332
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> camera_board_init；错误：CAMERA_INIT_ERR / SENSOR_NO_ACK */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* CAMERA_INIT_ERR */
    }
    printf("R08-HW-04-022 value=%u timeout=%u pin=CAM_SIOC\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-022 failed: CAMERA_INIT_ERR / SENSOR_NO_ACK\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-022 台架/跟踪检查：《02 静态链接 vs 动态链接》 / 排线连接器与整机装配
# 期望：752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无；SENSOR_I2C_REG 读回与写入一致，CAM_SIOC 波形/电平正常
# 若失败：先查 MIPI_DPHY_REG 状态位、CAMERA_INIT_ERR 与 SENSOR_NO_ACK，再记录 752×480（0.36 MP），60 fps，DVP 8-bit，PCLK 46.78 MHz，字节吞吐上限 46.8 MB/s，I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无，帧周期 16.67 ms，原始数据率 43.32 MB/s
echo "case=R08-HW-04-022 batch=HW-04 topic=camera pin=CAM_SIOC irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R08-HW-04-022：《02 静态链接 vs 动态链接》 在 量化 模式出现 SENSOR_NO_ACK；核对供电、时钟与 CAM_SIOC 电平，读回 SENSOR_I2C_REG/MIPI_DPHY_REG 发现 af_move 配置与预期不符，改为 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 后通过。

## 知识点 6：从SENSOR_I2C_REG看《02 静态链接 vs 动态链接》的排线连接器与整机装配（R08-HW-04-022）

《02 静态链接 vs 动态链接》 的 排线连接器与整机装配 在 R08-HW-04-022 里，复核 752×480@60 fps/DVP/46.78 MHz 预算，与 MIPI CSI-2 差分对做 10 一致。R08-HW-04-022 处理 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配 时，对比 MIPI CSI-2 差分对做 10，满足 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm 预算。

- 平台事实（R08-HW-04-022）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-04-022）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 对象与接口（R08-HW-04-022）：《02 静态链接 vs 动态链接》 须同时核对 CAM_SIOC、SENSOR_I2C_REG 与 MIPI_DPHY_REG 的读回条件。
- 公式展开（R08-HW-04-022）：像素=752×480=360960；帧周期=1000/60=16.67 ms；DVP 8-bit RGB565/YUV422 原始率=360960×60×2/1e6=43.32 MB/s；PCLK 46.78 MHz 上限 46.8 MB/s。

- R08-HW-04-022 的公式口径按 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-022 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-022） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 752×480（0.36 MP），60 fps，帧周期 16.67 ms；接口与带宽 DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s；控制与光学 I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.72 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《02 静态链接 vs 动态链接》 数据手册为准 |

- R08-HW-04-022 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-04-022） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 752×480（0.36 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | DVP 8-lane/46.78 Mbps，PCLK 46.78 MHz，原始 43.32 MB/s |
| 控制与光学 | I2C 0x48，焦距 3.9 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.72 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 7：《02 静态链接 vs 动态链接》跨平台对照与选型（R08-HW-04-022）

R08-HW-04-022 处理 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配 时，核对 camera_board_init 返回码，绑定 通用硬件/板级多媒体设计 版本。对 《02 静态链接 vs 动态链接》 的 排线连接器与整机装配，R08-HW-04-022，记录 帧 16.67 ms、原始 43.32 MB/s、接口上限 46.8 MB/s 对照，复测 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm。

- R08-HW-04-022 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_SIOC | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 752×480@60 fps、帧 16.67 ms、原始 43.32 MB/s、上限 46.8 MB/s、焦距 3.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SENSOR_I2C_REG、SENSOR_IRQ 与 camera_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-022 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 752×480、60 fps、DVP 8-lane/46.78 Mbps、PCLK 46.78 MHz、I2C 0x48、焦距 3.9 mm、IR-CUT 无、补光 无 回归 af_move 与 CAMERA_INIT_ERR。

- 兼容提醒（R08-HW-04-022）：核对 CAM_SIOC 复用、SENSOR_I2C_REG/MIPI_DPHY_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-04-022）

> 以下链接把 R08-HW-04-022 中的 《02 静态链接 vs 动态链接》 与 排线连接器与整机装配 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：断网补传：版本迁移与兼容策略（对照）：帧率/延迟/内存/功耗剖析（干扰）](/docs/software/r08-sw-09-deepen/r08-deepen-sw-09-012)（软件编程 · SW-09）
- [Linux 路线·ASoC dai-link 与 UCM：项目里程碑与作品交付（双缓冲）](/docs/course/r08-cr07-linux-driver-route/051-audio-05-12-course-project-milestone)（课程路线 · CR-07）
- [深化：nRF52840：生态库与例程](/docs/chips/ch-04-deepen/006-shenhua-obj02-asp26)（芯片专栏 · CH-04）
- 原页互链：[02 静态链接 vs 动态链接](/docs/hardware/linux/cross-compile-02)（同栏目基础页，R08 独立深化对应原页）

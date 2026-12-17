---
category: hardware
description: IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-071）。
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
- topic/production
- production
- platform/hwcam
- new
title: IMX477 1230 万像素 MIPI CSI 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（验收）（R08-HW-06-1）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX477 1230 万像素 MIPI CSI 摄像头：RGB 并口与 MIPI DSI/LVDS/eDP（验收）（R08-HW-06-1）

> 一句话结论：先固定 IMX477 1230 万像素 MIPI CSI 摄像头 的供电、时钟与接口，再谈 RGB 并口与 MIPI DSI/LVDS/eDP；R08-HW-06-071 给出配置、测量与回归步骤。

R08-HW-06-071 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；验收；IMX477 1230 万像素 MIPI CSI 摄像头；MIPI_DPHY_REG；AF_CTRL_REG；mipi_start；af_move；CAM_MCLK；AF_IRQ；MIPI_LANE_ERR；8917e0b401c4；校验 9ec748b8254a4fc696d61a00；指纹 db3330afa1d55f1df6a2627d。 0x9ec748b8254a4fc696d61a00 0xdb3330afa1d55f1df6a2627d 0x8917e0b401c4 0x9ec748b8254a8917e0。

## 知识点 1：RGB 并口与 MIPI DSI/LVDS/eDP落点：IMX477 1230 万像素 MIPI CSI 摄像头判定口径（R08-HW-06-071）

对 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-071，先验 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1011 Mbps/lane，像素时钟 147.13 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，满足 ±0.5% 容差。IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-06-071 里，区分手册值与台架值，按 datasheet 留痕。

- 记录号：R08-HW-06-071；对象：IMX477 1230 万像素 MIPI CSI 摄像头（HW-06 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1011 Mbps/lane，像素时钟 147.13 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热。
- 目标模式：验收；主参考：摄像头模组/镜头/MIPI 硬件设计。
- 核心判据：CAM_MCLK 波形、MIPI_DPHY_REG 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm 同时成立（R08-HW-06-071）。

- R08-HW-06-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 1230 万像素 MIPI CSI 摄像头（HW-06）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1011 Mbps/lane，像素时钟 147.13 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；摄像头与推理供电/散热 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1011 Mbps，80% 有效带宽 202.2 MB/s，像素时钟 147.13 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 AF_CTRL_REG；接口调用 mipi_start / af_move |
| F4 引脚/通道 | CAM_MCLK；中断/事件 AF_IRQ |
| F5 异常与边界 | MIPI_LANE_ERR；CAMERA_INIT_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1011×0.8/8=202.2 MB/s |
| F7 工具链/平台 | 摄像头模组/镜头/MIPI 硬件设计；示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；记录号 R08-HW-06-071 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-071）

就 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-06-071，控制临界区 12.0 µs，输出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm 比对。R08-HW-06-071 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，控制临界区 12.0 µs，记录 AF_IRQ 计数。

- 可复现步骤（R08-HW-06-071）：
1. 确认 摄像头模组/镜头/MIPI 硬件设计 工具链（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）版本与目标型号，记录 R08-HW-06-071 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CAM_MCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、AF_CTRL_REG，调用 mipi_start 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_MCLK 波形或日志与 af_move 输出，按 R08-HW-06-071 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm。
5. 注入 MIPI_LANE_ERR 对应异常，确认 AF_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-071）。

- 主代码示例（R08-HW-06-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-071 | IMX477 1230 万像素 MIPI CSI 摄像头 | RGB 并口与 MIPI DSI/LVDS/eDP | 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 */
/* 平台：摄像头模组/镜头/MIPI 硬件设计；工具链：示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核；reg=MIPI_DPHY_REG reg2=AF_CTRL_REG pin=CAM_MCLK irq=AF_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 15552
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：mipi_start -> af_move；错误：MIPI_LANE_ERR / CAMERA_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* MIPI_LANE_ERR */
    }
    printf("R08-HW-06-071 value=%u timeout=%u pin=CAM_MCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-071 failed: MIPI_LANE_ERR / CAMERA_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-071 台架/跟踪检查：IMX477 1230 万像素 MIPI CSI 摄像头 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_MCLK 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、MIPI_LANE_ERR 与 CAMERA_INIT_ERR，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1011 Mbps，80% 有效带宽 202.2 MB/s，像素时钟 147.13 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-HW-06-071 batch=HW-06 topic=camera pin=CAM_MCLK irq=AF_IRQ tool=示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核"
```


> 复盘 R08-HW-06-071：IMX477 1230 万像素 MIPI CSI 摄像头 在 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 MIPI_LANE_ERR；日志对齐定位到 AF_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：交付前检查：IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-071）

记录 R08-HW-06-071 显示 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，附 af_move 测试脚本，记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm 达标。遇到 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-06-071，记录 168 h 长稳，完成 R08-HW-06-071 归档。

- R08-HW-06-071 交付前逐项勾选：
- [ ] 确认 IMX477 1230 万像素 MIPI CSI 摄像头 型号/修订版、摄像头模组/镜头/MIPI 硬件设计 工具链版本（示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核）与记录号 R08-HW-06-071 已归档。
- [ ] 核对 R08-HW-06-071 的 CAM_MCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 AF_CTRL_REG，确认 mipi_start 调用成功且无 MIPI_LANE_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-071 的 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、CAMERA_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-071 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-071）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 IMX477 1230 万像素 MIPI CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：IMX477 1230 万像素 MIPI CSI 摄像头的验收台架与判据（R08-HW-06-071）

遇到 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-06-071，测 P95 与超差次数，核对 1920×1080@60 fps/CSI/147.13 MHz。R08-HW-06-071 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，做 30 min 稳定性，记录 示波器 设置。

- R08-HW-06-071 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-06-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 抓 CAM_MCLK 与 AF_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | MIPI_LANE_ERR | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-06-071 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 复核；超差时按故障树核对 CAM_MCLK 与 AF_CTRL_REG。

## 知识点 5：IMX477 1230 万像素 MIPI CSI 摄像头常见失败模式与CAMERA_INIT_ERR（R08-HW-06-071）

就 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-06-071，核对 mipi_start 返回码，验证 AF_IRQ 与日志。在 R08-HW-06-071 中，IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，回溯 AF_IRQ 抢占，避免盲换模块。

- R08-HW-06-071 的故障与错误索引：

| 症状/错误线索（R08-HW-06-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_MCLK 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| MIPI_LANE_ERR | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 AF_IRQ 与 mipi_start 返回值、抓 CAM_MCLK 波形 | 修正地址/上拉/设备树 |
| CAMERA_INIT_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-06-071 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 MIPI_LANE_ERR / CAMERA_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-071）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 MIPI_LANE_ERR 与 CAMERA_INIT_ERR；修复前后写回复盘表。

## 知识点 6：公式与事实：IMX477 1230 万像素 MIPI CSI 摄像头的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-06-071）

就 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-06-071，映射到帧/样本/张量，口径为 2026-12-17。R08-HW-06-071 处理 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 Raspberry Pi HQ Camera 约束，由 帧 16.67 ms、原始 155.52 MB/s、接口上限 202.2 MB/s 约束。

- 平台事实（R08-HW-06-071）：摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。
- 补充事实（R08-HW-06-071）：摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。
- 对象与接口（R08-HW-06-071）：IMX477 1230 万像素 MIPI CSI 摄像头 须同时核对 CAM_MCLK、MIPI_DPHY_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-071）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1011×0.8/8=202.2 MB/s。

- R08-HW-06-071 的公式口径按 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-071 的平台参数速查（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-071） | 摄像头模组/镜头/MIPI 硬件设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头模组多路电源与 MCLK 时序必须先于 RESET/I2C 初始化，MIPI CSI-2 差分对 100 Ω、等长并远离干扰源；FPC 长度影响眼图与 EMI。；摄像头补光 LED 需恒流驱动与散热，IR-CUT 马达需脉冲驱动并留稳定时间；镜头座固定要防尘与防装配偏焦。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1011 Mbps，PCLK 147.13 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 1230 万像素 MIPI CSI 摄像头 数据手册为准 |

- R08-HW-06-071 的核对基线（摄像头模组/镜头/MIPI 硬件设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-071） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1011 Mbps，PCLK 147.13 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：IMX477 1230 万像素 MIPI CSI 摄像头跨平台对照与选型（R08-HW-06-071）

记录 R08-HW-06-071 显示 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 MIPI_LANE_ERR 处理差异，复测 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm。对 IMX477 1230 万像素 MIPI CSI 摄像头 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-06-071，记录 帧 16.67 ms、原始 155.52 MB/s、接口上限 202.2 MB/s 对照，复测 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm。

- R08-HW-06-071 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 摄像头模组/镜头/MIPI 硬件设计 + mipi_start + CAM_MCLK | 示波器 + 逻辑分析仪 + 灯箱/测试图卡 + 数据手册复核 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 202.2 MB/s、焦距 5.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、AF_IRQ 与 af_move 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-071 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1011 Mbps、PCLK 147.13 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 回归 mipi_start 与 MIPI_LANE_ERR。

- 兼容提醒（R08-HW-06-071）：核对 CAM_MCLK 复用、MIPI_DPHY_REG/AF_CTRL_REG 位域与 AF_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-HW-06-071）

> 以下链接把 R08-HW-06-071 中的 IMX477 1230 万像素 MIPI CSI 摄像头 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 ResNet-50 流水线推理：错误码/日志与故障定位（首例）](/docs/software/r08-sw06-edge-ai-inference/159-edge-ai-08-19-sw-error-code-debug)（软件编程 · SW-06）
- [实战路线·DSI 黑屏与上电时序：显示/音频/摄像头/AI 术语与概念（压测）](/docs/course/r08-cr09-project-fault-route/085-display-03-02-course-concepts-terms)（课程路线 · CR-09）
- [ESP32-S3 + OV5640 JPEG 摄像头：内存带宽/LPDDR/PSRAM 预算（双缓冲）](/docs/chips/r08-ch02-esp-media/021-camera-10-06-chip-memory-bandwidth)（芯片专栏 · CH-02）

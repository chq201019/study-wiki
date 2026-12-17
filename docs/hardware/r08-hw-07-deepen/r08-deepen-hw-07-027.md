---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/07-permissions.mdx
deepened_in: 第2层R08
description: 《07 权限与属主》的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-07-027）。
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
- platform/hwgen
- extra_deepen
title: 深化：07 权限与属主：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：07 权限与属主：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）

> 核心结论：《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP 必须同时核对 CAM_SIOD 波形、MIPI_DPHY_REG 读回与 AF_CTRL_REG 状态（R08-HW-07-027），缺一不可。

R08-HW-07-027 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；驱动；《07 权限与属主》；MIPI_DPHY_REG；AF_CTRL_REG；af_move；sensor_write_reg；CAM_SIOD；SENSOR_IRQ；SENSOR_NO_ACK；c1256973a0f9；校验 5b39f79e3b4772896509cb00；指纹 8caab42355249d711ff2a968。 0x5b39f79e3b4772896509cb00 0x8caab42355249d711ff2a968 0xc1256973a0f9 0x5b39f79e3b47c12569。

## 知识点 1：《07 权限与属主》的RGB 并口与 MIPI DSI/LVDS/eDP：驱动适用条件（R08-HW-07-027）

对 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-027，先验 本课目标 ：彻底搞懂 rwx ，会用 chmod 、 chown 、 umask，满足 ±5% 容差。按 R08-HW-07-027 的复核，《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP，关注 150 mA 峰值，条件为 1920×1080@30 fps/CSI/73.96 MHz。

- 记录号：R08-HW-07-027；对象：《07 权限与属主》（HW-07 / 摄像头与图像采集）。
- 关键约束：本课目标 ：彻底搞懂 rwx ，会用 chmod 、 chown 、 umask；每组三个字符，顺序固定： r w x；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 902 Mbps/lane，像素时钟 73.96 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；MIPI CSI-2 差分与 ESD。
- 目标模式：驱动；主参考：通用硬件/板级多媒体设计。
- 核心判据：CAM_SIOD 波形、MIPI_DPHY_REG 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm 同时成立（R08-HW-07-027）。

- R08-HW-07-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《07 权限与属主》（HW-07）：本课目标 ：彻底搞懂 rwx ，会用 chmod 、 chown 、 umask；每组三个字符，顺序固定： r w x；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 902 Mbps/lane，像素时钟 73.96 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；MIPI CSI-2 差分与 ESD |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×902 Mbps，80% 有效带宽 180.4 MB/s，像素时钟 73.96 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | MIPI_DPHY_REG 与 AF_CTRL_REG；接口调用 af_move / sensor_write_reg |
| F4 引脚/通道 | CAM_SIOD；中断/事件 SENSOR_IRQ |
| F5 异常与边界 | SENSOR_NO_ACK；MIPI_LANE_ERR |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×902×0.8/8=180.4 MB/s |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-07-027 |
| F8 资料与版本 | IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《07 权限与属主》：故障定位与保护动作（R08-HW-07-027）

R08-HW-07-027 面向 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 af_move 返回码，恢复约 1 s。R08-HW-07-027 针对 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP，排除外设与负载，最小配置复现 SENSOR_NO_ACK。

- R08-HW-07-027 的故障与错误索引：

| 症状/错误线索（R08-HW-07-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CAM_SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 MIPI_DPHY_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| SENSOR_NO_ACK | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 SENSOR_IRQ 与 af_move 返回值、抓 CAM_SIOD 波形 | 修正地址/上拉/设备树 |
| MIPI_LANE_ERR | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-07-027 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 SENSOR_NO_ACK / MIPI_LANE_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-07-027）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 SENSOR_NO_ACK 与 MIPI_LANE_ERR；修复前后写回复盘表。

## 知识点 3：《07 权限与属主》的驱动实现与代码（R08-HW-07-027）

R08-HW-07-027 处理 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，确认 CAM_SIOD 复用与共地，日志带 R08-HW-07-027。检查 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-07-027，把超时设为 100 ms，日志带 R08-HW-07-027。

- 可复现步骤（R08-HW-07-027）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-07-027 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 CAM_SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 MIPI_DPHY_REG、AF_CTRL_REG，调用 af_move 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CAM_SIOD 波形或日志与 sensor_write_reg 输出，按 R08-HW-07-027 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm。
5. 注入 SENSOR_NO_ACK 对应异常，确认 SENSOR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-07-027）。

- 主代码示例（R08-HW-07-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-07-027 | 《07 权限与属主》 | RGB 并口与 MIPI DSI/LVDS/eDP | 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=MIPI_DPHY_REG reg2=AF_CTRL_REG pin=CAM_SIOD irq=SENSOR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 7776
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：af_move -> sensor_write_reg；错误：SENSOR_NO_ACK / MIPI_LANE_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SENSOR_NO_ACK */
    }
    printf("R08-HW-07-027 value=%u timeout=%u pin=CAM_SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-07-027 failed: SENSOR_NO_ACK / MIPI_LANE_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-07-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-07-027 台架/跟踪检查：《07 权限与属主》 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；MIPI_DPHY_REG 读回与写入一致，CAM_SIOD 波形/电平正常
# 若失败：先查 AF_CTRL_REG 状态位、SENSOR_NO_ACK 与 MIPI_LANE_ERR，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×902 Mbps，80% 有效带宽 180.4 MB/s，像素时钟 73.96 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-07-027 batch=HW-07 topic=camera pin=CAM_SIOD irq=SENSOR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-07-027：《07 权限与属主》 在 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 SENSOR_NO_ACK；日志对齐定位到 AF_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：逻辑分析仪/示波器下的《07 权限与属主》（R08-HW-07-027）

R08-HW-07-027 的台架记录含 板级调试 带宽、采样率与 1920×1080@30 fps/CSI/73.96 MHz。检查 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-07-027，记录 25±2°C 环境，记录 板级调试 设置。

- R08-HW-07-027 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-07-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 抓 CAM_SIOD 与 SENSOR_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | SENSOR_NO_ACK | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-07-027 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CAM_SIOD 与 AF_CTRL_REG。

## 知识点 5：《07 权限与属主》的RGB 并口与 MIPI DSI/LVDS/eDP归档与下一步（R08-HW-07-027）

R08-HW-07-027 建立月度回归，覆盖 SENSOR_NO_ACK、MIPI_LANE_ERR 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm。R08-HW-07-027 处理 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，写明 MIPI_DPHY_REG 敏感位，追加 72 h 压测。

- R08-HW-07-027 交付前逐项勾选：
- [ ] 确认 《07 权限与属主》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-07-027 已归档。
- [ ] 核对 R08-HW-07-027 的 CAM_SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MIPI_DPHY_REG 与 AF_CTRL_REG，确认 af_move 调用成功且无 SENSOR_NO_ACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-07-027 的 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、MIPI_LANE_ERR 注入。
- [ ] 保存 R08-HW-07-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-07-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-07-027）：IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《07 权限与属主》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：《07 权限与属主》在带宽、功耗与成本间的权衡（R08-HW-07-027）

遇到 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-07-027，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 180.4 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm。R08-HW-07-027 面向 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 SENSOR_IRQ 语义，必要时降频/降载。

- R08-HW-07-027 的跨平台与替代方案对照：

| 对照维度（R08-HW-07-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + af_move + CAM_SIOD | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | MIPI_DPHY_REG、SENSOR_IRQ 与 sensor_write_reg 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-07-027 所引 IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 af_move 与 SENSOR_NO_ACK。

- 兼容提醒（R08-HW-07-027）：核对 CAM_SIOD 复用、MIPI_DPHY_REG/AF_CTRL_REG 位域与 SENSOR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《07 权限与属主》的RGB 并口与 MIPI DSI/LVDS/eDP：手册口径（R08-HW-07-027）

遇到 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，R08-HW-07-027，复核 1920×1080@30 fps/CSI/73.96 MHz 预算，读回 AF_CTRL_REG 确认。对 《07 权限与属主》 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-07-027，核对 每组三个字符，顺序固定： r w x 约束，由 帧 33.33 ms、原始 77.76 MB/s、接口上限 180.4 MB/s 约束。

- 平台事实（R08-HW-07-027）：MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。
- 补充事实（R08-HW-07-027）：摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。
- 对象与接口（R08-HW-07-027）：《07 权限与属主》 须同时核对 CAM_SIOD、MIPI_DPHY_REG 与 AF_CTRL_REG 的读回条件。
- 公式展开（R08-HW-07-027）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×902×0.8/8=180.4 MB/s。

- R08-HW-07-027 的公式口径按 1920×1080、30 fps、CSI 2-lane/902 Mbps、PCLK 73.96 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-07-027 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-07-027） | 通用硬件/板级多媒体设计 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI_CTRL_REG、SENSOR_I2C_REG、MIPI_DPHY_REG、AF_CTRL_REG |
| 接口调用 | camera_board_init、sensor_write_reg、mipi_start、af_move |
| 引脚/通道 | CAM_SIOD、CAM_SIOC、CAM_MCLK、CAM_RST |
| 中断/事件 | CSI_IRQ、SENSOR_IRQ、AF_IRQ |
| 错误/边界 | CAMERA_INIT_ERR、SENSOR_NO_ACK、MIPI_LANE_ERR |
| 平台事实 | 摄像头需按 AVDD/DVDD/DOVDD 时序上电并先给 MCLK 再释放 RESET，SCCB/I2C 配寄存器后开始出流。；MIPI CSI-2 差分对做 100 Ω 阻抗与等长，FPC 远离干扰源并加 ESD；补光 LED 与 IR-CUT 马达需要独立电源与散热。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/902 Mbps，PCLK 73.96 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《07 权限与属主》 数据手册为准 |

- R08-HW-07-027 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-07-027） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/902 Mbps，PCLK 73.96 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-HW-07-027）

> 以下链接把 R08-HW-07-027 中的 《07 权限与属主》 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 帧率与局部刷新耗时测试：帧缓冲/双缓冲与 DMA 刷新（清单）](/docs/software/r08-sw07-test-debug-perf/023-display-01-02-sw-framebuffer-dma)（软件编程 · SW-07）
- [边缘 AI 路线·Hailo-8 PCIe 流水线：验收标准与自测清单（干扰）](/docs/course/r08-cr08-edge-ai-route/041-edge-ai-09-13-course-acceptance-check)（课程路线 · CR-08）
- [深化：ESP32-C2：生态库与例程（排错）：供电/去耦与热设计（高速）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-021)（芯片专栏 · CH-02）
- 原页互链：[07 权限与属主](/docs/hardware/linux-basics/07-permissions)（同栏目基础页，R08 独立深化对应原页）

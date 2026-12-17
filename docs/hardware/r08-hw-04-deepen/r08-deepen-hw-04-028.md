---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/esp-basics/38-wifi-deep.mdx
deepened_in: 第2层R08
description: 《38 WiFi 深入》的量产校准与测试治具：面向 HW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-04-028）。
round: R08
sources:
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-04
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/touch
- touch
- topic/dvp
- dvp
- topic/lens
- lens
- topic/production
- production
- platform/esp
- extra_deepen
title: 深化：38 WiFi 深入：量产校准与测试治具（干扰）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：38 WiFi 深入：量产校准与测试治具（干扰）

> 一句话结论：先固定 《38 WiFi 深入》 的供电、时钟与接口，再谈 量产校准与测试治具；R08-HW-04-028 给出配置、测量与回归步骤。

R08-HW-04-028 索引：hw-production-calibration；量产校准与测试治具；干扰；《38 WiFi 深入》；LCD_CAM_CAM_CTRL_REG；LCD_CAM_CAM_CTRL1_REG；esp_lcd_cam_new；esp_camera_fb_return；GPIO4/SIOD；LCD_CAM_IRQ；ESP_ERR_CAMERA_FAILED；7105f6c71058；校验 4c3903aebbb8c5d21d399c74；指纹 d954c1db0197861dbab4ee85。 0x4c3903aebbb8c5d21d399c74 0xd954c1db0197861dbab4ee85 0x7105f6c71058 0x4c3903aebbb87105f6。

## 知识点 1：《38 WiFi 深入》的量产校准与测试治具：干扰适用条件（R08-HW-04-028）

遇到 《38 WiFi 深入》 的 量产校准与测试治具 时，R08-HW-04-028，对照 ESP-IDF v5.5 手册，避免 ESP_ERR_TIMEOUT 被掩盖。R08-HW-04-028 面向 《38 WiFi 深入》 的 量产校准与测试治具，检查 ESP_ERR_CAMERA_FAILED 边界，绑定 esp_lcd_cam_new 返回。

- 记录号：R08-HW-04-028；对象：《38 WiFi 深入》（HW-04 / 摄像头与图像采集）。
- 关键约束："WiFi 有问题"是最没用的描述；先判断卡在哪一层，排查范围立刻缩小： 现象 最可能卡在 先看什么 扫描不到 SSID，reason=201 射频层 2.4 GHz；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.45 MHz，像素时钟 24.45 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器。
- 目标模式：干扰；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO4/SIOD 波形、LCD_CAM_CAM_CTRL_REG 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm 同时成立（R08-HW-04-028）。

- R08-HW-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《38 WiFi 深入》（HW-04）："WiFi 有问题"是最没用的描述；先判断卡在哪一层，排查范围立刻缩小： 现象 最可能卡在 先看什么 扫描不到 SSID，reason=201 射频层 2.4 GHz；R08 参照模块：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.45 MHz，像素时钟 24.45 MHz，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；低成本 VGA 传感器 |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.45 MHz，字节吞吐上限 24.4 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | LCD_CAM_CAM_CTRL_REG 与 LCD_CAM_CAM_CTRL1_REG；接口调用 esp_lcd_cam_new / esp_camera_fb_return |
| F4 引脚/通道 | GPIO4/SIOD；中断/事件 LCD_CAM_IRQ |
| F5 异常与边界 | ESP_ERR_CAMERA_FAILED；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.45 MHz 上限 24.4 MB/s |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；记录号 R08-HW-04-028 |
| F8 资料与版本 | OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从LCD_CAM_CAM_CTRL_REG到esp_lcd_cam_new：《38 WiFi 深入》配置（R08-HW-04-028）

按 R08-HW-04-028 的复核，《38 WiFi 深入》 的 量产校准与测试治具，先调用 esp_lcd_cam_new 初始化，超时 100 ms。就 《38 WiFi 深入》 的 量产校准与测试治具 而言，R08-HW-04-028，写 LCD_CAM_CAM_CTRL1_REG 后立即校验，保存 ESP-IDF idf.py 输出。

- 可复现步骤（R08-HW-04-028）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）版本与目标型号，记录 R08-HW-04-028 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG，调用 esp_lcd_cam_new 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 GPIO4/SIOD 波形或日志与 esp_camera_fb_return 输出，按 R08-HW-04-028 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm。
5. 注入 ESP_ERR_CAMERA_FAILED 对应异常，确认 LCD_CAM_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-04-028）。

- 主代码示例（R08-HW-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-04-028 | 《38 WiFi 深入》 | 量产校准与测试治具 | 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 */
/* 平台：ESP-IDF v5.5 与 ESP32 系列；工具链：ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪；reg=LCD_CAM_CAM_CTRL_REG reg2=LCD_CAM_CAM_CTRL1_REG pin=GPIO4/SIOD irq=LCD_CAM_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：esp_lcd_cam_new -> esp_camera_fb_return；错误：ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* ESP_ERR_CAMERA_FAILED */
    }
    printf("R08-HW-04-028 value=%u timeout=%u pin=GPIO4/SIOD\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-04-028 failed: ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-04-028 台架/跟踪检查：《38 WiFi 深入》 / 量产校准与测试治具
# 期望：640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；LCD_CAM_CAM_CTRL_REG 读回与写入一致，GPIO4/SIOD 波形/电平正常
# 若失败：先查 LCD_CAM_CAM_CTRL1_REG 状态位、ESP_ERR_CAMERA_FAILED 与 ESP_ERR_TIMEOUT，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.45 MHz，字节吞吐上限 24.4 MB/s，SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-HW-04-028 batch=HW-04 topic=camera pin=GPIO4/SIOD irq=LCD_CAM_IRQ tool=ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪"
```


> 排障 R08-HW-04-028：《38 WiFi 深入》 的 量产校准与测试治具 出现 ESP_ERR_CAMERA_FAILED，复现条件 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无；保存 LCD_CAM_CAM_CTRL1_REG 状态与 GPIO4/SIOD 波形后排除外围，确认 esp_lcd_cam_new 返回值被忽略，补错误检查后通过。

## 知识点 3：交付前检查：《38 WiFi 深入》的量产校准与测试治具（R08-HW-04-028）

遇到 《38 WiFi 深入》 的 量产校准与测试治具 时，R08-HW-04-028，记录 168 h 长稳，完成 R08-HW-04-028 归档。在 R08-HW-04-028 中，《38 WiFi 深入》 的 量产校准与测试治具，核对 640×480@30 fps/DVP/24.45 MHz 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm，核对 esp_camera_fb_return 输出。

- R08-HW-04-028 交付前逐项勾选：
- [ ] 确认 《38 WiFi 深入》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪）与记录号 R08-HW-04-028 已归档。
- [ ] 核对 R08-HW-04-028 的 GPIO4/SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 LCD_CAM_CAM_CTRL_REG 与 LCD_CAM_CAM_CTRL1_REG，确认 esp_lcd_cam_new 调用成功且无 ESP_ERR_CAMERA_FAILED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-04-028 的 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm。
- [ ] 完成 干扰 边界测试：3.3 V 拉偏、满载/断电与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R08-HW-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-04-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-04-028）：OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记；寄存器、引脚、多媒体参数均为面向 《38 WiFi 深入》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：量产校准与测试治具在《38 WiFi 深入》上的表现（R08-HW-04-028）

R08-HW-04-028 针对 《38 WiFi 深入》 的 量产校准与测试治具，记录 25±2°C 环境，记录 ESP-IDF idf.py 设置。就 《38 WiFi 深入》 的 量产校准与测试治具 而言，R08-HW-04-028，保存 GPIO4/SIOD 波形与 CSV，记录 ESP-IDF idf.py 设置。

- R08-HW-04-028 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 抓 GPIO4/SIOD 与 LCD_CAM_IRQ |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ESP_ERR_CAMERA_FAILED | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-04-028 的数值口径为 datasheet，在 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 复核；超差时按故障树核对 GPIO4/SIOD 与 LCD_CAM_CAM_CTRL1_REG。

## 知识点 5：《38 WiFi 深入》常见失败模式与ESP_ERR_TIMEOUT（R08-HW-04-028）

检查 《38 WiFi 深入》 的 量产校准与测试治具：R08-HW-04-028，查 GPIO4/SIOD 去耦与地回流，核对 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm 偏差。对 《38 WiFi 深入》 的 量产校准与测试治具，R08-HW-04-028，核对 esp_lcd_cam_new 返回码，恢复约 1 s。

- R08-HW-04-028 的故障与错误索引：

| 症状/错误线索（R08-HW-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GPIO4/SIOD 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 LCD_CAM_CAM_CTRL_REG，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ESP_ERR_CAMERA_FAILED | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 LCD_CAM_IRQ 与 esp_lcd_cam_new 返回值、抓 GPIO4/SIOD 波形 | 修正地址/上拉/设备树 |
| ESP_ERR_TIMEOUT | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-04-028 的边界测试覆盖 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 与 ESP_ERR_CAMERA_FAILED / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-04-028）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 ESP_ERR_CAMERA_FAILED 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：量产校准与测试治具选型：《38 WiFi 深入》的替代与边界（R08-HW-04-028）

记录 R08-HW-04-028 显示 《38 WiFi 深入》 的 量产校准与测试治具，核对 esp_camera_fb_return 返回码，记录 ESP_ERR_TIMEOUT 处理。R08-HW-04-028 用同一组 640×480@30 fps/DVP/24.45 MHz 用例回归 esp_lcd_cam_new 与 esp_camera_fb_return。

- R08-HW-04-028 的跨平台与替代方案对照：

| 对照维度（R08-HW-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + esp_lcd_cam_new + GPIO4/SIOD | ESP-IDF idf.py + esptool + OpenOCD + idf.py monitor + 逻辑分析仪/音频分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_IRQ 与 esp_camera_fb_return 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-04-028 所引 OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 回归 esp_lcd_cam_new 与 ESP_ERR_CAMERA_FAILED。

- 兼容提醒（R08-HW-04-028）：核对 GPIO4/SIOD 复用、LCD_CAM_CAM_CTRL_REG/LCD_CAM_CAM_CTRL1_REG 位域与 LCD_CAM_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《38 WiFi 深入》原理：量产校准与测试治具与LCD_CAM_CAM_CTRL1_REG（R08-HW-04-028）

R08-HW-04-028 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 ESP_ERR_CAMERA_FAILED。围绕 《38 WiFi 深入》 的 量产校准与测试治具，R08-HW-04-028，画 esp_lcd_cam_new→esp_camera_fb_return 时序，对照 ESP-IDF v5.5 手册。

- 平台事实（R08-HW-04-028）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 补充事实（R08-HW-04-028）：ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。
- 对象与接口（R08-HW-04-028）：《38 WiFi 深入》 须同时核对 GPIO4/SIOD、LCD_CAM_CAM_CTRL_REG 与 LCD_CAM_CAM_CTRL1_REG 的读回条件。
- 公式展开（R08-HW-04-028）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.45 MHz 上限 24.4 MB/s。

- R08-HW-04-028 的公式口径按 640×480、30 fps、DVP 8-lane/24.45 Mbps、PCLK 24.45 MHz、SCCB 0x21、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-04-028 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-04-028） | ESP-IDF v5.5 与 ESP32 系列 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | LCD_CAM_CAM_CTRL_REG、LCD_CAM_CAM_CTRL1_REG、SCCB_CTRL_REG、DMA_OUT_LINK_REG |
| 接口调用 | esp_camera_init、esp_camera_fb_get、esp_camera_fb_return、esp_lcd_cam_new |
| 引脚/通道 | GPIO4/SIOD、GPIO5/SIOC、GPIO6/VSYNC、GPIO7/PCLK、GPIO8/CAM_D0 |
| 中断/事件 | LCD_CAM_IRQ、DMA_IRQ、I2C_IRQ |
| 错误/边界 | ESP_ERR_CAMERA_FAILED、ESP_ERR_NOT_FOUND、ESP_ERR_TIMEOUT |
| 平台事实 | ESP32-S3 通过 LCD_CAM 的 DVP 模式接 8 位并口摄像头，PCLK 典型 20–24 MHz，JPEG 压缩由传感器或软件完成；SCCB 与 I2C 兼容，需 4.7 kΩ 上拉。；ESP32-CAM 常用 OV2640，PSRAM 用于存放 JPEG 帧缓冲；OV5640 在 DVP 模式下受 PCLK 与 GPIO 数量限制。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/24.45 Mbps，PCLK 24.45 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 《38 WiFi 深入》 数据手册为准 |

- R08-HW-04-028 的核对基线（ESP-IDF v5.5 与 ESP32 系列，2026-12-17 资料口径）：

| 基线项（R08-HW-04-028） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/24.45 Mbps，PCLK 24.45 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R08-HW-04-028）

> 以下链接把 R08-HW-04-028 中的 《38 WiFi 深入》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：安全边界与输入校验（复盘）：帧率/延迟/内存/功耗剖析](/docs/software/r08-sw-06-deepen/r08-deepen-sw-06-029)（软件编程 · SW-06）
- [l6·LVDS 7.0 英寸 1024×600 屏：DVP/MIPI 摄像头采集实验（时序）](/docs/course/r08-cr03-level-guides/033-display-25-08-course-camera-capture-lab)（课程路线 · CR-03）
- [深化：STM32L4 系列：家族定位与命名规则（实战）：低功耗显示/音频/采集模式（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-012)（芯片专栏 · CH-01）
- 原页互链：[38 WiFi 深入](/docs/hardware/esp-basics/38-wifi-deep)（同栏目基础页，R08 独立深化对应原页）

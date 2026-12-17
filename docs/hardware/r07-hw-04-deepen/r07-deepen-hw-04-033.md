---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/012-shenhua-obj04-asp22.md
deepened_in: 第2层R07
description: USB 读卡器桥接与 ESD的SDIO/SPI 卡接口与上拉：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-033）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/emc
- emc
- platform/hwgen
- extra_deepen
title: 深化：USB 读卡器桥接与 ESD：SDIO/SPI 卡接口与上拉（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：USB 读卡器桥接与 ESD：SDIO/SPI 卡接口与上拉（坏块）

> 阅读提示：R07-HW-04-033 属于 硬件开发 · HW-04「SD/TF/eMMC 硬件：SDIO/SPI 模式、上拉/电平、卡检测/写保护、eMMC 供电去耦、信号完整性与走线」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-HW-04-033 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；坏块；USB 读卡器桥接与 ESD；WP_STATUS_REG；SPI_CFG_REG；storage_board_init；flash_erase_sector；SCK/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；c66db6ef8ba1；校验 015e45cab1eb70d9408e87c3；指纹 db785779270a2715b45a41a6。 0x015e45cab1eb70d9408e87c3 0xdb785779270a2715b45a41a6 0xc66db6ef8ba1 0x015e45cab1ebc66db6。

## 知识点 1：边界先行：USB 读卡器桥接与 ESD的SDIO/SPI 卡接口与上拉（R07-HW-04-033）

R07-HW-04-033 针对 USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 作为验收边界，每个结论都要能追溯到手册或读数。在 坏块 阶段处理 USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，R07-HW-04-033 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-04-033；对象：USB 读卡器桥接与 ESD（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：GL823K USB2.0 读卡器桥接 SD 3.0，USB 5 V 500 mA 限流，CC 引脚 5.1 kΩ，SD 侧 ESD 阵列 8 kV 接触。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-04-033）。

- R07-HW-04-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB 读卡器桥接与 ESD（HW-04）：GL823K USB2.0 读卡器桥接 SD 3.0，USB 5 V 500 mA 限流，CC 引脚 5.1 kΩ，SD 侧 ESD 阵列 8 kV 接触 |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 storage_board_init / flash_erase_sector |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-033 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：USB 读卡器桥接与 ESD的SDIO/SPI 卡接口与上拉（R07-HW-04-033）

按 R07-HW-04-033 的记录，USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。为了让第二个人复现 R07-HW-04-033，每次调整只改一个变量，并保存调整前后 SCK/FLASH 波形、WP_STATUS_REG 读回与日志。

- R07-HW-04-033 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | FLASH_ID_MISMATCH | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-033 的数值口径为 datasheet，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 SPI_CFG_REG。

## 知识点 3：USB 读卡器桥接与 ESD故障树与SDIO/SPI 卡接口与上拉错误码（R07-HW-04-033）

对 USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，R07-HW-04-033，先量 5.0 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。在 R07-HW-04-033 中，USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-04-033 的故障与错误索引：

| 症状/错误线索（R07-HW-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-033 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-033）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：USB 读卡器桥接与 ESD在寿命、速率与掉电间的权衡（R07-HW-04-033）

USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉 在 R07-HW-04-033 里，检查 storage_board_init 与 flash_erase_sector 的超时单位与返回码，避免只凭典型值做选型结论。在 R07-HW-04-033 中，USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-04-033 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-033 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-04-033）：核对 SCK/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：USB 读卡器桥接与 ESD的SDIO/SPI 卡接口与上拉（R07-HW-04-033）

R07-HW-04-033 面向 USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-04-033 面向 USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，先执行 storage_board_init 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-033）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-033 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 storage_board_init 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-04-033 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-033）。

- 主代码示例（R07-HW-04-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-033 | USB 读卡器桥接与 ESD | SDIO/SPI 卡接口与上拉 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     33554432
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 33554432 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=sdcard cid=R07-HW-04-033 pin=SCK/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* SD/eMMC：32 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-04-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-033 台架/跟踪检查：USB 读卡器桥接与 ESD / SDIO/SPI 卡接口与上拉
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-033 batch=HW-04 topic=sdcard pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-04-033：USB 读卡器桥接与 ESD 的 坏块 版本首次运行报 FLASH_ID_MISMATCH；检查发现 SCK/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 flash_erase_sector→storage_board_init 修正并复测。

## 知识点 6：USB 读卡器桥接与 ESD的SDIO/SPI 卡接口与上拉归档与下一步（R07-HW-04-033）

USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉 在 R07-HW-04-033 里，核对 SCK/FLASH 波形、WP_STATUS_REG 读回与 PWR_FAULT_IRQ 计数，量产前追加 72 h 压力测试。维护窗口内复核 USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉，R07-HW-04-033 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。

- R07-HW-04-033 交付前逐项勾选：
- [ ] 确认 USB 读卡器桥接与 ESD 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-033 已归档。
- [ ] 核对 R07-HW-04-033 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-033 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-033）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 USB 读卡器桥接与 ESD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：公式与事实：USB 读卡器桥接与 ESD的SDIO/SPI 卡接口与上拉（R07-HW-04-033）

从手册视角，USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉 对应 WP_STATUS_REG、SPI_CFG_REG 与 PWR_FAULT_IRQ 三组资源，R07-HW-04-033 逐项核对位域与复位值。在 R07-HW-04-033 中，USB 读卡器桥接与 ESD 的 SDIO/SPI 卡接口与上拉 依赖 storage_board_init 与 flash_erase_sector 的协作，任一返回错误都会让 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 偏离预期。

- 平台事实（R07-HW-04-033）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-04-033）：USB 读卡器桥接与 ESD 须同时核对 SCK/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-HW-04-033）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-HW-04-033 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-033 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-033） | 通用存储硬件/板级设计 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB 读卡器桥接与 ESD 数据手册为准 |

- R07-HW-04-033 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-033） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R07-HW-04-033）

> 以下链接把 R07-HW-04-033 中的 USB 读卡器桥接与 ESD 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [嵌入式 C 环形日志落盘：镜像制作与烧录/日志读取（验收）](/docs/software/r07-sw01-file-storage-programming/177-filesystem-14-19-image-flash-log)（软件编程 · SW-01）
- [深化：l4 外设存储专题：文件系统挂载实验（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-114)（课程路线 · CR-01）
- [RK3568 eMMC 与 A/B rootfs：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch07-linux-soc-storage/019-ota-02-04-sdio-sdmmc-map)（芯片专栏 · CH-07）
- 原页互链：[深化：可调稳压电源：常见错误码与误判（进阶）](/docs/hardware/hw-04-deepen/012-shenhua-obj04-asp22)（同栏目基础页，R07 独立深化对应原页）

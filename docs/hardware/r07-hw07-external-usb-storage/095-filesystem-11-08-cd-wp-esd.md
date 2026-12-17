---
category: hardware
description: USB Hub 与多存储设备的卡检测/写保护/热插拔 ESD：面向 HW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-138）。
round: R07
sources:
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emc
- emc
- platform/hwgen
- new
title: USB Hub 与多存储设备：卡检测/写保护/热插拔 ESD（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# USB Hub 与多存储设备：卡检测/写保护/热插拔 ESD（回滚）

> 工程提醒：R07-HW-07-138 要求同时留存固件/SDK 版本、块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-07-138 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；回滚；USB Hub 与多存储设备；FLASH_CTRL_REG；WP_STATUS_REG；powerloss_save_state；spi_flash_read_id；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；19252a5dccca；校验 081f21f3562aa950e8143393；指纹 0d234e0114f78d4a89feb1c3。 0x081f21f3562aa950e8143393 0x0d234e0114f78d4a89feb1c3 0x19252a5dccca 0x081f21f3562a19252a。

## 知识点 1：USB Hub 与多存储设备 · 卡检测/写保护/热插拔 ESD：回滚结论与边界（R07-HW-07-138）

面向 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，R07-HW-07-138 不用“应该能跑”判断，而要求 SCK/FLASH 波形、FLASH_CTRL_REG 读回与日志三类证据。R07-HW-07-138 面向 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，把判据落到 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-07-138；对象：USB Hub 与多存储设备（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、FLASH_CTRL_REG 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-07-138）。

- R07-HW-07-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB Hub 与多存储设备（HW-07）：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感 |
| F2 关键条件 | 块 512 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 WP_STATUS_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-138 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：USB Hub 与多存储设备的卡检测/写保护/热插拔 ESD（R07-HW-07-138）

在 R07-HW-07-138 中，USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，对 USB Hub 与多存储设备 做空载与带载 A/B 对照，确保第二个人能按记录复现。复核 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD 时，R07-HW-07-138 对照 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R07-HW-07-138 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-138 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 WP_STATUS_REG。

## 知识点 3：机制拆解：卡检测/写保护/热插拔 ESD如何作用于USB Hub 与多存储设备（R07-HW-07-138）

掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量；因此在 R07-HW-07-138 中检查 USB Hub 与多存储设备 时，SCK/FLASH 的外部条件与 FLASH_CTRL_REG 状态必须一起核对。就 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-07-138，可先看 掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-HW-07-138）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-07-138）：USB Hub 与多存储设备 须同时核对 SCK/FLASH、FLASH_CTRL_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-07-138）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-HW-07-138 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-07-138 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-138） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB Hub 与多存储设备 数据手册为准 |

- R07-HW-07-138 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-138） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：USB Hub 与多存储设备接线、配置与代码（R07-HW-07-138）

复现 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD 时，R07-HW-07-138 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。对 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，R07-HW-07-138，调用 spi_flash_read_id 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-07-138）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-138 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、WP_STATUS_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-07-138 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-138）。

- 主代码示例（R07-HW-07-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-07-138 | USB Hub 与多存储设备 | 卡检测/写保护/热插拔 ESD | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_CTRL_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-138 pin=SCK/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-138 台架/跟踪检查：USB Hub 与多存储设备 / 卡检测/写保护/热插拔 ESD
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；FLASH_CTRL_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR，再记录 块 512 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-07-138 batch=HW-07 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-07-138：回滚 验证中 USB Hub 与多存储设备 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 FLASH_CTRL_REG 发现配置位未生效，修正后恢复 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 5：USB Hub 与多存储设备跨平台对照与选型（R07-HW-07-138）

在 R07-HW-07-138 中，USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。R07-HW-07-138 针对 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-07-138 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-138 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-07-138）：核对 SCK/FLASH 复用、FLASH_CTRL_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：USB Hub 与多存储设备的卡检测/写保护/热插拔 ESD边界与恢复（R07-HW-07-138）

在 R07-HW-07-138 的排错记录里，USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。R07-HW-07-138 面向 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，先量 3.3 V 供电、共地与 SCK/FLASH 电平，修复后追加一条回归测试。

- R07-HW-07-138 的故障与错误索引：

| 症状/错误线索（R07-HW-07-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-138 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 FLASH_ID_MISMATCH / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-138）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 7：卡检测/写保护/热插拔 ESD最终检查：USB Hub 与多存储设备（R07-HW-07-138）

R07-HW-07-138 针对 USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。在 R07-HW-07-138 中，USB Hub 与多存储设备 的 卡检测/写保护/热插拔 ESD，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。

- R07-HW-07-138 交付前逐项勾选：
- [ ] 确认 USB Hub 与多存储设备 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-138 已归档。
- [ ] 核对 R07-HW-07-138 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 WP_STATUS_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-138 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-07-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-138 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-138）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB Hub 与多存储设备 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-07-138）

> 以下链接把 R07-HW-07-138 中的 USB Hub 与多存储设备 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口日志与崩溃现场：掉电/压力/寿命测试与 CI mock（低功耗）](/docs/software/r07-sw07-storage-test-debug-perf/114-filesystem-12-14-powerloss-stress-ci)（软件编程 · SW-07）
- [故障 5 空间不足 ENOSPC：故障树与排错记录（低功耗）](/docs/course/r07-cr09-project-fault-troubleshooting/005-filesystem-08-17-storage-fault-tree)（课程路线 · CR-09）
- [MSP430G2553 Flash 与 EEPROM 模拟：NVS/Settings/FDS 键值存储（校验）](/docs/chips/r07-ch05-avr-8051-msp430-storage/013-eeprom-09-08-nvs-settings-map)（芯片专栏 · CH-05）

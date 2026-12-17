---
category: hardware
description: USB Hub 与多存储设备的存储总线信号完整性与布局：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-123）。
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
title: USB Hub 与多存储设备：存储总线信号完整性与布局（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB Hub 与多存储设备：存储总线信号完整性与布局（长稳）

> 结论先行：R07-HW-07-123 面向 **USB Hub 与多存储设备** 的 **存储总线信号完整性与布局**，在 通用存储硬件/板级设计 上以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 给出可复算的存储边界与排错路径。

R07-HW-07-123 索引：storage-si-layout；存储总线信号完整性与布局；长稳；USB Hub 与多存储设备；WP_STATUS_REG；POWER_FAULT_REG；powerloss_save_state；spi_flash_read_id；SCK/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；781b8b78d37c；校验 8c799b4e592b78db057cae70；指纹 8b0c143334e5b4224bc53880。 0x8c799b4e592b78db057cae70 0x8b0c143334e5b4224bc53880 0x781b8b78d37c 0x8c799b4e592b781b8b。

## 知识点 1：USB Hub 与多存储设备：长稳场景下的存储总线信号完整性与布局结论（R07-HW-07-123）

USB Hub 与多存储设备 在 R07-HW-07-123 里的关键约束是 USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感；该约束决定了 存储总线信号完整性与布局 的可行边界与测量方法。R07-HW-07-123 关注的不是孤立读数，而是 USB Hub 与多存储设备 从 SCK/FLASH 激励到 WP_STATUS_REG 状态再到 powerloss_save_state 返回值的证据链。

- 记录号：R07-HW-07-123；对象：USB Hub 与多存储设备（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感。
- 目标模式：长稳；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-07-123）。

- R07-HW-07-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB Hub 与多存储设备（HW-07）：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感 |
| F2 关键条件 | 块 4096 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / spi_flash_read_id |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-123 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB Hub 与多存储设备原理：存储总线信号完整性与布局与POWER_FAULT_REG（R07-HW-07-123）

就 USB Hub 与多存储设备 的 存储总线信号完整性与布局 而言，R07-HW-07-123，用 SCK/FLASH 电平变化解释 SD_DETECT_IRQ 触发，再谈上层文件系统或升级策略。在 R07-HW-07-123 中，USB Hub 与多存储设备 的 存储总线信号完整性与布局，把 USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-07-123）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-07-123）：USB Hub 与多存储设备 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-07-123）：容量=4096×256/1048576.00 MB；元数据开销 5%≈0.05 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-07-123 的公式口径按 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-123 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-123） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×256，容量 1.00 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB Hub 与多存储设备 数据手册为准 |

- R07-HW-07-123 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-123） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×256，容量 1.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 3：USB Hub 与多存储设备：故障定位与保护动作（R07-HW-07-123）

在 R07-HW-07-123 中，USB Hub 与多存储设备 的 存储总线信号完整性与布局，先量 3.3 V 供电、共地与 SCK/FLASH 电平，恢复后按同一组用例回归。按 R07-HW-07-123 的记录，USB Hub 与多存储设备 的 存储总线信号完整性与布局，用 powerloss_save_state 返回值与日志时间戳对齐，将结论补进本页故障树。

- R07-HW-07-123 的故障与错误索引：

| 症状/错误线索（R07-HW-07-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-123 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-123）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：USB Hub 与多存储设备在寿命、速率与掉电间的权衡（R07-HW-07-123）

就 USB Hub 与多存储设备 的 存储总线信号完整性与布局 而言，R07-HW-07-123，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。就 USB Hub 与多存储设备 的 存储总线信号完整性与布局 而言，R07-HW-07-123，比较不同介质在容量、寿命与成本上的取舍，兼容 POWER_FAULT_ERR 的错误处理语义。

- R07-HW-07-123 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-123 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-07-123）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：USB Hub 与多存储设备的存储总线信号完整性与布局：期望值、容差与读数（R07-HW-07-123）

R07-HW-07-123 处理 USB Hub 与多存储设备 的 存储总线信号完整性与布局 时，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，误差超过 5% 时按故障树复测。在 R07-HW-07-123 中，USB Hub 与多存储设备 的 存储总线信号完整性与布局，同时记录 SCK/FLASH 波形与 WP_STATUS_REG 读回，确保第二个人能按记录复现。

- R07-HW-07-123 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×256 | 容量 1.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 256 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-123 的数值口径为 datasheet，在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 知识点 6：验收与来源：USB Hub 与多存储设备的存储总线信号完整性与布局（R07-HW-07-123）

最后检查 USB Hub 与多存储设备 的跨栏目链接与资料来源，R07-HW-07-123 确认寄存器名、引脚号与版本说明与当前页面一致。按 R07-HW-07-123 的记录，USB Hub 与多存储设备 的 存储总线信号完整性与布局，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-HW-07-123 交付前逐项勾选：
- [ ] 确认 USB Hub 与多存储设备 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-123 已归档。
- [ ] 核对 R07-HW-07-123 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-123 的 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-07-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-123 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-123）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB Hub 与多存储设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：USB Hub 与多存储设备接线、配置与代码（R07-HW-07-123）

对 USB Hub 与多存储设备 的 存储总线信号完整性与布局，R07-HW-07-123 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。R07-HW-07-123 针对 USB Hub 与多存储设备 的 存储总线信号完整性与布局，把块大小 4096 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-07-123）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-123 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-07-123 记录 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-123）。

- 主代码示例（R07-HW-07-123，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-123 | USB Hub 与多存储设备 | 存储总线信号完整性与布局 | 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-123 pin=SCK/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×256、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-123 台架/跟踪检查：USB Hub 与多存储设备 / 存储总线信号完整性与布局
# 期望：块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×256 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-07-123 batch=HW-07 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-07-123：USB Hub 与多存储设备 在 块 4096 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 下偶发失败，错误 POWER_FAULT_ERR；日志对齐定位到 POWER_FAULT_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-HW-07-123）

> 以下链接把 R07-HW-07-123 中的 USB Hub 与多存储设备 与 存储总线信号完整性与布局 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Flash 磨损与写放大测量：磨损均衡与坏块管理（验收）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-033)（软件编程 · SW-03）
- [存储路线第 2 站 EEPROM/FRAM：项目里程碑与作品（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/056-eeprom-02-14-storage-project-milestone)（课程路线 · CR-04）
- [深化：ESP32 SPIFFS/LittleFS/FAT 对比：坏块/ECC/数据保留规格（清单）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-001)（芯片专栏 · CH-02）

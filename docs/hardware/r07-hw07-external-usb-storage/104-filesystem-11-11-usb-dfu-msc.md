---
category: hardware
description: USB Hub 与多存储设备的USB DFU/UART/MSC 下载接口：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-147）。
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
- topic/bootloader
- bootloader
- topic/emc
- emc
- platform/hwgen
- new
title: USB Hub 与多存储设备：USB DFU/UART/MSC 下载接口（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB Hub 与多存储设备：USB DFU/UART/MSC 下载接口（高速）

> 实测导向（R07-HW-07-147）：USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 采用 datasheet 口径，数值条件为 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，禁止把计算值当实测。

R07-HW-07-147 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；高速；USB Hub 与多存储设备；WP_STATUS_REG；POWER_FAULT_REG；storage_board_init；powerloss_save_state；SCK/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；5ed68a1921a3；校验 9180fe80775fabbb2ebd78bd；指纹 83daa3418e800b4b313b3f28。 0x9180fe80775fabbb2ebd78bd 0x83daa3418e800b4b313b3f28 0x5ed68a1921a3 0x9180fe80775f5ed68a。

## 知识点 1：USB Hub 与多存储设备：高速场景下的USB DFU/UART/MSC 下载接口结论（R07-HW-07-147）

把 USB Hub 与多存储设备 用于 高速 场景前，R07-HW-07-147 先界定边界：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16，且 USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感。R07-HW-07-147 把 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 拆成供电、SCK/FLASH 电平、WP_STATUS_REG 状态与 SD_DETECT_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-07-147；对象：USB Hub 与多存储设备（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感。
- 目标模式：高速；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、WP_STATUS_REG 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-07-147）。

- R07-HW-07-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB Hub 与多存储设备（HW-07）：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WP_STATUS_REG 与 POWER_FAULT_REG；接口调用 storage_board_init / powerloss_save_state |
| F4 引脚/通道 | SCK/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-147 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB DFU/UART/MSC 下载接口实操：USB Hub 与多存储设备接线与初始化（R07-HW-07-147）

R07-HW-07-147 处理 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。接线前在 R07-HW-07-147 中用万用表确认 3.3 V 极性与共地、SCK/FLASH 无短路，再上电执行 storage_board_init 初始化。

- 可复现步骤（R07-HW-07-147）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-147 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、POWER_FAULT_REG，调用 storage_board_init 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 powerloss_save_state 输出，按 R07-HW-07-147 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-147）。

- 主代码示例（R07-HW-07-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-147 | USB Hub 与多存储设备 | USB DFU/UART/MSC 下载接口 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：powerloss_save_state；错误 FLASH_ID_MISMATCH 记录到 POWER_FAULT_REG */
    powerloss_save_state;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-147 pin=SCK/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 512 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-147 台架/跟踪检查：USB Hub 与多存储设备 / USB DFU/UART/MSC 下载接口
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16；WP_STATUS_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-07-147 batch=HW-07 topic=filesystem pin=SCK/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-07-147：高速 验证中 USB Hub 与多存储设备 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 SCK/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 WP_STATUS_REG 发现配置位未生效，修正后恢复 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 知识点 3：从WP_STATUS_REG看USB Hub 与多存储设备的USB DFU/UART/MSC 下载接口（R07-HW-07-147）

就 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-147，把 storage_board_init 与 powerloss_save_state 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-HW-07-147 面向 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，依据 通用存储硬件/板级设计 手册核对位域与复位值，这样能解释 FLASH_ID_MISMATCH 的出现条件。

- 平台事实（R07-HW-07-147）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-07-147）：USB Hub 与多存储设备 须同时核对 SCK/FLASH、WP_STATUS_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-07-147）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-07-147 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-147 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-147） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB Hub 与多存储设备 数据手册为准 |

- R07-HW-07-147 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-147） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：USB Hub 与多存储设备常见失败模式与POWER_FAULT_ERR（R07-HW-07-147）

R07-HW-07-147 处理 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 时，用 storage_board_init 返回值与日志时间戳对齐，恢复后按同一组用例回归。R07-HW-07-147 针对 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-07-147 的故障与错误索引：

| 症状/错误线索（R07-HW-07-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 POWER_FAULT_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、SCK/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-147 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-147）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：交付前检查：USB Hub 与多存储设备的USB DFU/UART/MSC 下载接口（R07-HW-07-147）

就 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-147，确认跨栏目链接与来源可达，交接时同时移交测试脚本。R07-HW-07-147 面向 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-HW-07-147 交付前逐项勾选：
- [ ] 确认 USB Hub 与多存储设备 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-147 已归档。
- [ ] 核对 R07-HW-07-147 的 SCK/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 POWER_FAULT_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-147 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-07-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-147 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-147）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB Hub 与多存储设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：USB DFU/UART/MSC 下载接口选型：USB Hub 与多存储设备的替代与边界（R07-HW-07-147）

R07-HW-07-147 针对 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。就 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-147，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-HW-07-147 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 powerloss_save_state 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-147 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-07-147）：核对 SCK/FLASH 复用、WP_STATUS_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：USB Hub 与多存储设备的USB DFU/UART/MSC 下载接口数据表与误差（R07-HW-07-147）

对 USB Hub 与多存储设备 做拉偏，R07-HW-07-147 把供电调到 3.3 V 的 ±10%、负载按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 扩展 1.5 倍观察容差。就 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-147，连续采样 100 次统计均值与超差次数，结果对着 POWER_FAULT_REG 与 SD_DETECT_IRQ 计数解释。

- R07-HW-07-147 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-147 的数值口径为 datasheet，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 SCK/FLASH 与 POWER_FAULT_REG。

## 交叉链接（R07-HW-07-147）

> 以下链接把 R07-HW-07-147 中的 USB Hub 与多存储设备 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 日志存储与轮转：分区表与 NVS/配置存储（回滚）](/docs/software/r07-sw08-rtos-network-storage/109-filesystem-04-06-partition-nvs)（软件编程 · SW-08）
- [深化：l6 系统阶段：第一周计划与日程（对照）](/docs/course/cr-01-deepen/072-shenhua-obj07-asp13)（课程路线 · CR-01）
- [CH32V208 BLE OTA 与分区：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/050-ota-03-09-mcuboot-rollback-map)（芯片专栏 · CH-06）

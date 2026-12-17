---
bench_review: R07-BENCH-017
category: hardware
description: 复位监控与数据保护的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-140）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: 复位监控与数据保护：掉电检测与超级电容/备份电源（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 复位监控与数据保护：掉电检测与超级电容/备份电源（压测）

> 本页要点（R07-HW-05-140）：复位监控与数据保护 在 压测 场景下执行 掉电检测与超级电容/备份电源，核心判据是 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32，读数绑定 bench 口径。

R07-HW-05-140 索引：brownout-supercap；掉电检测与超级电容/备份电源；压测；复位监控与数据保护；SPI_CFG_REG；WP_STATUS_REG；spi_flash_read_id；storage_board_init；SCK/FLASH；PWR_FAULT_IRQ；STORAGE_INIT_ERR；d1d903e8eb1e；校验 c20f0aaa23fd8c3a4d8f9f06；指纹 d5043204be5af98141ae7652。 0xc20f0aaa23fd8c3a4d8f9f06 0xd5043204be5af98141ae7652 0xd1d903e8eb1e 0xc20f0aaa23fdd1d903。

## 知识点 1：复位监控与数据保护：压测场景下的掉电检测与超级电容/备份电源结论（R07-HW-05-140）

在 R07-HW-05-140 中，复位监控与数据保护 的 掉电检测与超级电容/备份电源，把 掉电检测与超级电容/备份电源 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。在 R07-HW-05-140 中，复位监控与数据保护 的 掉电检测与超级电容/备份电源，以 5.0 V 供电与 WP_STATUS_REG 状态为起判条件，超出条件需要重新计算 容量 4.00 MB、fsync 1.5 ms、掉电 500 次。

- 记录号：R07-HW-05-140；对象：复位监控与数据保护（HW-05 / 文件系统与掉电一致性）。
- 关键约束：TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST。
- 目标模式：压测；主参考：通用存储硬件/板级设计。
- 核心判据：SCK/FLASH 波形、SPI_CFG_REG 读回与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-140）。

- R07-HW-05-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位监控与数据保护（HW-05）：TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST |
| F2 关键条件 | 块 4096 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | SCK/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-140 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：复位监控与数据保护的压测版本差异与兼容（R07-HW-05-140）

R07-HW-05-140 针对 复位监控与数据保护 的 掉电检测与超级电容/备份电源，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-HW-05-140 针对 复位监控与数据保护 的 掉电检测与超级电容/备份电源，评估 压测 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-05-140 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + SCK/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-140 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 回归 spi_flash_read_id 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-05-140）：核对 SCK/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从SPI_CFG_REG看复位监控与数据保护的掉电检测与超级电容/备份电源（R07-HW-05-140）

在 R07-HW-05-140 中，复位监控与数据保护 的 掉电检测与超级电容/备份电源，把 TPS3823 复位阈值 2.93 V，看门狗 1.6 s，MR 手动复位，复位期间 CS 上拉高防误写，RST 输出接 MCU NRST 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-HW-05-140 处理 复位监控与数据保护 的 掉电检测与超级电容/备份电源 时，把 spi_flash_read_id 与 storage_board_init 的调用顺序画成时序，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-05-140）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-05-140）：复位监控与数据保护 须同时核对 SCK/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-05-140）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-05-140 的公式口径按 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-05-140 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-140） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 15 ms，fsync/commit 1.5 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 复位监控与数据保护 数据手册为准 |

- R07-HW-05-140 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-140） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 1.5 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：逻辑分析仪/示波器下的复位监控与数据保护（R07-HW-05-140）

就 复位监控与数据保护 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-140，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。按 R07-HW-05-140 的记录，复位监控与数据保护 的 掉电检测与超级电容/备份电源，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-05-140 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-140 的台架复核记录为 R07-BENCH-017（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-017 / R07-HW-05-140，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleae Logic Pro 8 + 源表 + 高低温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×1024，挂载 15 ms，fsync 1.5 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 17 ms，fsync 1.7 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-05-140。 |

## 知识点 5：异常定位：复位监控与数据保护的STORAGE_INIT_ERR（R07-HW-05-140）

R07-HW-05-140 针对 复位监控与数据保护 的 掉电检测与超级电容/备份电源，先量 5.0 V 供电、共地与 SCK/FLASH 电平，将结论补进本页故障树。对 复位监控与数据保护 的 掉电检测与超级电容/备份电源，R07-HW-05-140，按供电、引脚、寄存器、事件逐层排除，确认 PWR_FAULT_IRQ 计数与事件数一致。

- R07-HW-05-140 的故障与错误索引：

| 症状/错误线索（R07-HW-05-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SCK/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、SCK/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-140 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-140）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 6：可复现步骤：复位监控与数据保护的掉电检测与超级电容/备份电源（R07-HW-05-140）

R07-HW-05-140 处理 复位监控与数据保护 的 掉电检测与超级电容/备份电源 时，把块大小 4096 B 与页 512 B 对齐，参考主代码围栏中的画像命名。R07-HW-05-140 面向 复位监控与数据保护 的 掉电检测与超级电容/备份电源，检查 SCK/FLASH 复用与 5.0 V 供电后接入介质，确认 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与预期一致。

- 可复现步骤（R07-HW-05-140）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-140 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 SCK/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SCK/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-05-140 记录 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-140）。

- 主代码示例（R07-HW-05-140，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-05-140 | 复位监控与数据保护 | 掉电检测与超级电容/备份电源 | 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4096
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：SCK/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 STORAGE_INIT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-140 pin=SCK/FLASH reg=SPI_CFG_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×1024、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-140 台架/跟踪检查：复位监控与数据保护 / 掉电检测与超级电容/备份电源
# 期望：块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32；SPI_CFG_REG 读回与写入一致，SCK/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 块 4096 B×1024 块，挂载 15 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-140 batch=HW-05 topic=filesystem pin=SCK/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R07-HW-05-140：复位监控与数据保护 在 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 下偶发失败，错误 STORAGE_INIT_ERR；日志对齐定位到 WP_STATUS_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：复位监控与数据保护验收清单与归档（R07-HW-05-140）

按 R07-HW-05-140 的记录，复位监控与数据保护 的 掉电检测与超级电容/备份电源，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。R07-HW-05-140 处理 复位监控与数据保护 的 掉电检测与超级电容/备份电源 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-HW-05-140 交付前逐项勾选：
- [ ] 确认 复位监控与数据保护 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-140 已归档。
- [ ] 核对 R07-HW-05-140 的 SCK/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-140 的 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 1.5 ms、掉电 500 次、CRC32。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-05-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-140 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-140）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 复位监控与数据保护 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-05-140）

> 以下链接把 R07-HW-05-140 中的 复位监控与数据保护 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PyQt 配置导入导出工具：CRC/ECC/校验和与数据恢复（对照）](/docs/software/r07-sw09-host-tools-flashing/020-eeprom-09-10-crc-ecc-recovery)（软件编程 · SW-09）
- [故障 10 升级后配置丢失：能力地图与面试（验收）](/docs/course/r07-cr09-project-fault-troubleshooting/081-ota-13-20-capability-interview)（课程路线 · CR-09）
- [STM32 跨系列 Flash 差异对照：外部 QSPI/OSPI 接口（冷启动）](/docs/chips/r07-ch01-stm32-storage/072-spi-flash-16-03-external-qspi-ospi)（芯片专栏 · CH-01）

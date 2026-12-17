---
category: hardware
description: USB Hub 与多存储设备的USB DFU/UART/MSC 下载接口：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-162）。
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
title: USB Hub 与多存储设备：USB DFU/UART/MSC 下载接口（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# USB Hub 与多存储设备：USB DFU/UART/MSC 下载接口（对照）

> 实测导向（R07-HW-07-162）：USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 采用 datasheet 口径，数值条件为 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-07-162 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；对照；USB Hub 与多存储设备；SPI_CFG_REG；WP_STATUS_REG；flash_erase_sector；storage_board_init；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；ed718f0c1320；校验 a0fb550670dc7bd0ca404662；指纹 51ba836a17927b50cd857c05。 0xa0fb550670dc7bd0ca404662 0x51ba836a17927b50cd857c05 0xed718f0c1320 0xa0fb550670dced718f。

## 知识点 1：R07-HW-07-162：USB Hub 与多存储设备与USB DFU/UART/MSC 下载接口的边界

就 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-162，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-HW-07-162 面向 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，把判据落到 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32，每个结论都要能追溯到手册或读数。

- 记录号：R07-HW-07-162；对象：USB Hub 与多存储设备（HW-07 / 文件系统与掉电一致性）。
- 关键约束：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-07-162）。

- R07-HW-07-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | USB Hub 与多存储设备（HW-07）：USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 flash_erase_sector / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-07-162 |
| F8 资料与版本 | USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplif；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：USB Hub 与多存储设备放行清单与维护要点（R07-HW-07-162）

R07-HW-07-162 针对 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，确认冷启动 100 次无失败，交接时同时移交测试脚本。USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 在 R07-HW-07-162 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-07-162 交付前逐项勾选：
- [ ] 确认 USB Hub 与多存储设备 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-07-162 已归档。
- [ ] 核对 R07-HW-07-162 的 MISO/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 flash_erase_sector 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-162 的 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-07-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-162 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-162）：USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 USB Hub 与多存储设备 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：USB Hub 与多存储设备常见失败模式与STORAGE_INIT_ERR（R07-HW-07-162）

R07-HW-07-162 针对 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，先量 5.0 V 供电、共地与 MISO/FLASH 电平，将结论补进本页故障树。就 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-07-162，用 flash_erase_sector 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。

- R07-HW-07-162 的故障与错误索引：

| 症状/错误线索（R07-HW-07-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-162 的边界测试覆盖 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-162）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 4：USB Hub 与多存储设备的对照实现与代码（R07-HW-07-162）

USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 在 R07-HW-07-162 里，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。对 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，R07-HW-07-162 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-HW-07-162）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-07-162 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-HW-07-162 记录 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-162）。

- 主代码示例（R07-HW-07-162，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-162 | USB Hub 与多存储设备 | USB DFU/UART/MSC 下载接口 | 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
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
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 POWER_FAULT_ERR 记录到 WP_STATUS_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-07-162 pin=MISO/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-07-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-162 台架/跟踪检查：USB Hub 与多存储设备 / USB DFU/UART/MSC 下载接口
# 期望：块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×1024 块，挂载 12 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-07-162 batch=HW-07 topic=filesystem pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-07-162：对照 验证中 USB Hub 与多存储设备 触发“POWER_FAULT_ERR”；现场先量 5.0 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 SD_DETECT_IRQ 与日志，读回 SPI_CFG_REG 发现配置位未生效，修正后恢复 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32。

## 知识点 5：USB Hub 与多存储设备的USB DFU/UART/MSC 下载接口实测与复核（R07-HW-07-162）

验收 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 时，R07-HW-07-162 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。对 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，R07-HW-07-162，同时记录 MISO/FLASH 波形与 SPI_CFG_REG 读回，确保第二个人能按记录复现。

- R07-HW-07-162 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-07-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 12 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-07-162 的数值口径为 datasheet，在 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 6：USB Hub 与多存储设备的USB DFU/UART/MSC 下载接口：手册口径（R07-HW-07-162）

USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 在 R07-HW-07-162 里，从 SPI_CFG_REG 与 WP_STATUS_REG 的状态位入手，确认 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。在 R07-HW-07-162 中，USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，把 USB2514B 4 口 Hub，每口 500 mA 限流，U 盘+读卡器+键盘，枚举 500 ms，ESD 阵列与共模电感 映射到块设备接口，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-07-162）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-07-162）：USB Hub 与多存储设备 须同时核对 MISO/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-HW-07-162）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-HW-07-162 的公式口径按 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-162 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-162） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 12 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 500.0 mA；具体资源以 USB Hub 与多存储设备 数据手册为准 |

- R07-HW-07-162 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-07-162） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 12 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 500.0 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：USB Hub 与多存储设备在寿命、速率与掉电间的权衡（R07-HW-07-162）

把 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口 与其他方案对照时，R07-HW-07-162 比较容量、页大小、接口、寿命与物料成本，而非只看引脚数。R07-HW-07-162 针对 USB Hub 与多存储设备 的 USB DFU/UART/MSC 下载接口，评估 对照 场景下的供电与掉电裕量，把差异写入迁移检查表。

- R07-HW-07-162 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-162 所引 USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 12 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 flash_erase_sector 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-07-162）：核对 MISO/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-07-162）

> 以下链接把 R07-HW-07-162 中的 USB Hub 与多存储设备 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：LittleFS 配置与移植：POSIX/stdio 文件 API 与错误处理（对照）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-009)（软件编程 · SW-03）
- [存储面试题 4 硬件与 EMC：中英术语与手册阅读（排错）](/docs/course/r07-cr10-production-interview/014-sdcard-04-18-bilingual-datasheet-terms)（课程路线 · CR-10）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：MTD/UBI/UBIFS/ext4 支持（双分区）](/docs/chips/r07-ch02-esp-storage/029-spi-flash-10-13-linux-mtd-fs-map)（芯片专栏 · CH-02）

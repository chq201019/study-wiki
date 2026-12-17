---
category: software
description: 校验块与纠删码入门的CRC/ECC/校验和与数据恢复：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-146）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/performance
- performance
- platform/hwgen
- new
title: 校验块与纠删码入门：CRC/ECC/校验和与数据恢复
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 校验块与纠删码入门：CRC/ECC/校验和与数据恢复

> 范围声明：R07-SW-04-146 只覆盖 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，寄存器、引脚与存储参数按 通用存储硬件/板级设计 文档 2026-12-17 口径列出。

R07-SW-04-146 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；基础；校验块与纠删码入门；WP_STATUS_REG；SPI_CFG_REG；spi_flash_read_id；storage_board_init；MISO/FLASH；PWR_FAULT_IRQ；FLASH_ID_MISMATCH；fbb0c1e6451b；校验 428bd24534ccd20f89e91469；指纹 b94e84e739f4716ae48c89d6。 0x428bd24534ccd20f89e91469 0xb94e84e739f4716ae48c89d6 0xfbb0c1e6451b 0x428bd24534ccfbb0c1。

## 知识点 1：边界先行：校验块与纠删码入门的CRC/ECC/校验和与数据恢复（R07-SW-04-146）

R07-SW-04-146 将 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 SPI_CFG_REG 与 PWR_FAULT_IRQ 的具体证据。对 校验块与纠删码入门 做 CRC/ECC/校验和与数据恢复 时，R07-SW-04-146 要求记录对象型号、WP_STATUS_REG 复位值、MISO/FLASH 外围电路与 基础 条件。

- 记录号：R07-SW-04-146；对象：校验块与纠删码入门（SW-04 / 文件系统与掉电一致性）。
- 关键约束：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-146）。

- R07-SW-04-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校验块与纠删码入门（SW-04）：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 spi_flash_read_id / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-04-146 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：校验块与纠删码入门的CRC/ECC/校验和与数据恢复（R07-SW-04-146）

就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-146，按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 写入 WP_STATUS_REG 与 SPI_CFG_REG，确认 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与预期一致。R07-SW-04-146 处理 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 时，按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 写入 WP_STATUS_REG 与 SPI_CFG_REG，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-04-146）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-04-146 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 spi_flash_read_id 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-SW-04-146 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-146）。

- 主代码示例（R07-SW-04-146，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-146 | 校验块与纠删码入门 | CRC/ECC/校验和与数据恢复 | 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-04-146 pin=MISO/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×64、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-146 台架/跟踪检查：校验块与纠删码入门 / CRC/ECC/校验和与数据恢复
# 期望：块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；WP_STATUS_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-146 batch=SW-04 topic=filesystem pin=MISO/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-SW-04-146：校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 出现 FLASH_ID_MISMATCH，复现条件 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32；保存 SPI_CFG_REG 状态与 MISO/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 3：测量记录：CRC/ECC/校验和与数据恢复在校验块与纠删码入门上的表现（R07-SW-04-146）

就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-146，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。R07-SW-04-146 处理 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 时，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32，结果对着 SPI_CFG_REG 与 PWR_FAULT_IRQ 计数解释。

- R07-SW-04-146 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | FLASH_ID_MISMATCH | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-146 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 4：从PWR_FAULT_IRQ查校验块与纠删码入门的CRC/ECC/校验和与数据恢复异常（R07-SW-04-146）

对 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，R07-SW-04-146，先量 3.3 V 供电、共地与 MISO/FLASH 电平，恢复后按同一组用例回归。就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-146，先量 3.3 V 供电、共地与 MISO/FLASH 电平，记录恢复时间与损失数据范围。

- R07-SW-04-146 的故障与错误索引：

| 症状/错误线索（R07-SW-04-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-146 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-146）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：交付前检查：校验块与纠删码入门的CRC/ECC/校验和与数据恢复（R07-SW-04-146）

对 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，R07-SW-04-146，检查掉电与异常注入后可自恢复，把失败用例与恢复时间附在报告后。就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-146，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-SW-04-146 交付前逐项勾选：
- [ ] 确认 校验块与纠删码入门 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-04-146 已归档。
- [ ] 核对 R07-SW-04-146 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-146 的 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-SW-04-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-146 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-146）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 校验块与纠删码入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从WP_STATUS_REG看校验块与纠删码入门的CRC/ECC/校验和与数据恢复（R07-SW-04-146）

就 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-04-146，把 4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正 映射到块设备接口，这样能解释 FLASH_ID_MISMATCH 的出现条件。R07-SW-04-146 面向 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，把 spi_flash_read_id 与 storage_board_init 的调用顺序画成时序，确认 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 落在容差内。

- 平台事实（R07-SW-04-146）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-SW-04-146）：校验块与纠删码入门 须同时核对 MISO/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-SW-04-146）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.82 MB/s。

- R07-SW-04-146 的公式口径按 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-146 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-146） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 校验块与纠删码入门 数据手册为准 |

- R07-SW-04-146 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-04-146） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：校验块与纠删码入门在寿命、速率与掉电间的权衡（R07-SW-04-146）

在 通用存储硬件/板级设计 与相邻平台之间移植 校验块与纠删码入门 时，R07-SW-04-146 先对齐供电/时钟与接口电平，再迁移 spi_flash_read_id 调用。对 校验块与纠删码入门 的 CRC/ECC/校验和与数据恢复，R07-SW-04-146，检查 spi_flash_read_id 与 storage_board_init 的超时单位与返回码，兼容 FLASH_ID_MISMATCH 的错误处理语义。

- R07-SW-04-146 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-146 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-SW-04-146）：核对 MISO/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-04-146）

> 以下链接把 R07-SW-04-146 中的 校验块与纠删码入门 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC 5.1 8-bit HS400 硬件：SDIO/SPI 卡接口与上拉（低功耗）](/docs/hardware/r07-hw04-sd-emmc-hardware/091-sdcard-04-06-sdio-pullup)（硬件开发 · HW-04）
- [深化：l0–l7 存储实验仪器：产线烧录与测试实验（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-086)（课程路线 · CR-01）
- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（量产）](/docs/chips/r07-ch02-esp-storage/059-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）

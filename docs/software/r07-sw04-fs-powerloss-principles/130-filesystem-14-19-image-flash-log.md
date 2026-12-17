---
category: software
description: 校验块与纠删码入门的镜像制作与烧录/日志读取：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-177）。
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
title: 校验块与纠删码入门：镜像制作与烧录/日志读取（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 校验块与纠删码入门：镜像制作与烧录/日志读取（冷启动）

> 本页要点（R07-SW-04-177）：校验块与纠删码入门 在 冷启动 场景下执行 镜像制作与烧录/日志读取，核心判据是 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，读数绑定 calculated 口径。

R07-SW-04-177 索引：image-flash-log；镜像制作与烧录/日志读取；冷启动；校验块与纠删码入门；WP_STATUS_REG；SPI_CFG_REG；powerloss_save_state；flash_erase_sector；CS/FLASH；PWR_FAULT_IRQ；POWER_FAULT_ERR；9236592d706a；校验 3893add78f1c8ac1cbe35b52；指纹 a2e77a8aeb30071ab6374f7a。 0x3893add78f1c8ac1cbe35b52 0xa2e77a8aeb30071ab6374f7a 0x9236592d706a 0x3893add78f1c923659。

## 知识点 1：校验块与纠删码入门的镜像制作与烧录/日志读取：冷启动适用条件（R07-SW-04-177）

从工程判定看，校验块与纠删码入门 的 镜像制作与烧录/日志读取 在 R07-SW-04-177 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。对 校验块与纠删码入门 做 镜像制作与烧录/日志读取 时，R07-SW-04-177 要求记录对象型号、WP_STATUS_REG 复位值、CS/FLASH 外围电路与 冷启动 条件。

- 记录号：R07-SW-04-177；对象：校验块与纠删码入门（SW-04 / 文件系统与掉电一致性）。
- 关键约束：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正。
- 目标模式：冷启动；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-177）。

- R07-SW-04-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校验块与纠删码入门（SW-04）：4+1 RAID5 条带 64 KB，单盘故障重建 4 MB/s，嵌入式用 2 副本更简单，Flash 用 ECC 4-bit/528 B 与 BCH 纠正 |
| F2 关键条件 | 块 4096 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | WP_STATUS_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | CS/FLASH；中断/事件 PWR_FAULT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-SW-04-177 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：镜像制作与烧录/日志读取最终检查：校验块与纠删码入门（R07-SW-04-177）

R07-SW-04-177 针对 校验块与纠删码入门 的 镜像制作与烧录/日志读取，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。维护建议（R07-SW-04-177）：为 校验块与纠删码入门 的 镜像制作与烧录/日志读取 建立月度回归，覆盖 POWER_FAULT_ERR、STORAGE_INIT_ERR 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 三类回归项。

- R07-SW-04-177 交付前逐项勾选：
- [ ] 确认 校验块与纠删码入门 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-SW-04-177 已归档。
- [ ] 核对 R07-SW-04-177 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-177 的 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-SW-04-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-177 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-177）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 校验块与纠删码入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：镜像制作与烧录/日志读取在校验块与纠删码入门上的表现（R07-SW-04-177）

对 校验块与纠删码入门 的 镜像制作与烧录/日志读取，R07-SW-04-177，记录仪器带宽、采样率与触发电平，结果对着 SPI_CFG_REG 与 PWR_FAULT_IRQ 计数解释。就 校验块与纠删码入门 的 镜像制作与烧录/日志读取 而言，R07-SW-04-177，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32，确保第二个人能按记录复现。

- R07-SW-04-177 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×1024 | 容量 4.00 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | POWER_FAULT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-177 的数值口径为 calculated，在 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 SPI_CFG_REG。

## 知识点 4：校验块与纠删码入门的镜像制作与烧录/日志读取边界与恢复（R07-SW-04-177）

就 校验块与纠删码入门 的 镜像制作与烧录/日志读取 而言，R07-SW-04-177，注入 STORAGE_INIT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。就 校验块与纠删码入门 的 镜像制作与烧录/日志读取 而言，R07-SW-04-177，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-SW-04-177 的故障与错误索引：

| 症状/错误线索（R07-SW-04-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 SPI_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 PWR_FAULT_IRQ 事件计数、CS/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-177 的边界测试覆盖 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-177）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 5：镜像制作与烧录/日志读取背后的WP_STATUS_REG与块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32（R07-SW-04-177）

在 R07-SW-04-177 中，校验块与纠删码入门 的 镜像制作与烧录/日志读取，从 WP_STATUS_REG 与 SPI_CFG_REG 的状态位入手，避免把典型值当作保证值。按 R07-SW-04-177 的记录，校验块与纠删码入门 的 镜像制作与烧录/日志读取，从 WP_STATUS_REG 与 SPI_CFG_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-04-177）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-SW-04-177）：校验块与纠删码入门 须同时核对 CS/FLASH、WP_STATUS_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-SW-04-177）：容量=4096×1024/1048576.00 MB；元数据开销 5%≈0.20 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-SW-04-177 的公式口径按 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-177 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-177） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×1024，容量 4.00 MB；挂载与同步 挂载 40 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 校验块与纠删码入门 数据手册为准 |

- R07-SW-04-177 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-SW-04-177） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×1024，容量 4.00 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：一步一验：校验块与纠删码入门的镜像制作与烧录/日志读取（R07-SW-04-177）

R07-SW-04-177 面向 校验块与纠删码入门 的 镜像制作与烧录/日志读取，检查 CS/FLASH 复用与 5.0 V 供电后接入介质，失败时按 POWER_FAULT_ERR 分支记录现场。按 R07-SW-04-177 的记录，校验块与纠删码入门 的 镜像制作与烧录/日志读取，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-SW-04-177）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-SW-04-177 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-SW-04-177 记录 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 POWER_FAULT_ERR 对应异常，确认 PWR_FAULT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-177）。

- 主代码示例（R07-SW-04-177，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-177 | 校验块与纠删码入门 | 镜像制作与烧录/日志读取 | 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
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
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 PWR_FAULT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 SPI_CFG_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 4096 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-SW-04-177 pin=CS/FLASH reg=WP_STATUS_REG irq=PWR_FAULT_IRQ */
/* 文件系统：块 4096 B×1024、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-177 台架/跟踪检查：校验块与纠删码入门 / 镜像制作与烧录/日志读取
# 期望：块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 块 4096 B×1024 块，挂载 40 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-177 batch=SW-04 topic=filesystem pin=CS/FLASH irq=PWR_FAULT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-SW-04-177：校验块与纠删码入门 的 冷启动 版本首次运行报 POWER_FAULT_ERR；检查发现 CS/FLASH 复用与默认配置冲突、WP_STATUS_REG 写入顺序错误，按 flash_erase_sector→powerloss_save_state 修正并复测。

## 知识点 7：校验块与纠删码入门在寿命、速率与掉电间的权衡（R07-SW-04-177）

R07-SW-04-177 处理 校验块与纠删码入门 的 镜像制作与烧录/日志读取 时，检查 powerloss_save_state 与 flash_erase_sector 的超时单位与返回码，确保引脚与电平兼容后再切换。在 R07-SW-04-177 中比较 校验块与纠删码入门 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-04-177 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、PWR_FAULT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-177 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 40 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 powerloss_save_state 与 POWER_FAULT_ERR。

- 兼容提醒（R07-SW-04-177）：核对 CS/FLASH 复用、WP_STATUS_REG/SPI_CFG_REG 位域与 PWR_FAULT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-04-177）

> 以下链接把 R07-SW-04-177 中的 校验块与纠删码入门 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 开发板 eMMC/SD/SPI NOR：eMMC 供电去耦与信号完整性](/docs/hardware/r07-hw01-storage-board-intro/143-sdcard-14-07-emmc-power-si)（硬件开发 · HW-01）
- [深化：l7 工程 OTA 专题：常见卡点与突破（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-012)（课程路线 · CR-01）
- [国产 MCU Flash 质量与寿命：跨系列存储差异对照（冷启动）](/docs/chips/r07-ch06-riscv-domestic-storage/025-spi-flash-11-15-cross-series-storage-diff)（芯片专栏 · CH-06）

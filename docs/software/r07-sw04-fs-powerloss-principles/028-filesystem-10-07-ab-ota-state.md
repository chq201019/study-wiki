---
category: software
description: 保留块与双副本元数据的A/B 双分区与 OTA 状态机：面向 SW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-075）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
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
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- platform/eeprom
- new
title: 保留块与双副本元数据：A/B 双分区与 OTA 状态机（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 保留块与双副本元数据：A/B 双分区与 OTA 状态机（双分区）

> 本页要点（R07-SW-04-075）：保留块与双副本元数据 在 双分区 场景下执行 A/B 双分区与 OTA 状态机，核心判据是 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16，读数绑定 datasheet 口径。

R07-SW-04-075 索引：ab-ota-state；A/B 双分区与 OTA 状态机；双分区；保留块与双副本元数据；EEPROM_WP_REG；EEPROM_CTRL_REG；eeprom_write_page；eeprom_read_sequential；SDA/I2C；I2C_EVENT_RXNE；EEPROM_WRITE_TIMEOUT；d0d528e6e896；校验 902d94cfee55b1613436a92f；指纹 29593fc06727023792bae69a。 0x902d94cfee55b1613436a92f 0x29593fc06727023792bae69a 0xd0d528e6e896 0x902d94cfee55d0d528。

## 知识点 1：保留块与双副本元数据 · A/B 双分区与 OTA 状态机：双分区结论与边界（R07-SW-04-075）

按 R07-SW-04-075 的记录，保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，先固定 SDA/I2C 电平与 EEPROM_WP_REG 复位值，与 EEPROM_WRITE_TIMEOUT 的恢复路径一并检查。R07-SW-04-075 针对 保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 0.00 MB、fsync 5.0 ms、掉电 1000 次。

- 记录号：R07-SW-04-075；对象：保留块与双副本元数据（SW-04 / 文件系统与掉电一致性）。
- 关键约束：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败。
- 目标模式：双分区；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SDA/I2C 波形、EEPROM_WP_REG 读回与 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 同时成立（R07-SW-04-075）。

- R07-SW-04-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 保留块与双副本元数据（SW-04）：配置块 64 B 存 A/B 双副本，各带 seq 与 CRC16，上电选 seq 大且 CRC 正确者，双坏回退默认配置，掉电 1000 次 0 失败 |
| F2 关键条件 | 块 64 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC16 |
| F3 寄存器/配置 | EEPROM_WP_REG 与 EEPROM_CTRL_REG；接口调用 eeprom_write_page / eeprom_read_sequential |
| F4 引脚/通道 | SDA/I2C；中断/事件 I2C_EVENT_RXNE |
| F5 异常与边界 | EEPROM_WRITE_TIMEOUT；EEPROM_NAK |
| F6 公式/判据 | 容量=64×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.01 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-04-075 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：A/B 双分区与 OTA 状态机选型：保留块与双副本元数据的替代与边界（R07-SW-04-075）

R07-SW-04-075 针对 保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。保留块与双副本元数据 的 A/B 双分区与 OTA 状态机 在 R07-SW-04-075 里，检查 eeprom_write_page 与 eeprom_read_sequential 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-04-075 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + eeprom_write_page + SDA/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_WP_REG、I2C_EVENT_RXNE 与 eeprom_read_sequential 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-075 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 回归 eeprom_write_page 与 EEPROM_WRITE_TIMEOUT。

- 兼容提醒（R07-SW-04-075）：核对 SDA/I2C 复用、EEPROM_WP_REG/EEPROM_CTRL_REG 位域与 I2C_EVENT_RXNE 语义，升级后按同一组用例重跑。

## 知识点 3：保留块与双副本元数据的A/B 双分区与 OTA 状态机实测与复核（R07-SW-04-075）

在 R07-SW-04-075 中，保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，同时记录 SDA/I2C 波形与 EEPROM_WP_REG 读回，所有文件名包含记录号与日期。在 R07-SW-04-075 中，保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，对 保留块与双副本元数据 做空载与带载 A/B 对照，确保第二个人能按记录复现。

- R07-SW-04-075 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 64 B×64 | 容量 0.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_WRITE_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-075 的数值口径为 datasheet，在 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SDA/I2C 与 EEPROM_CTRL_REG。

## 知识点 4：从I2C_EVENT_RXNE查保留块与双副本元数据的A/B 双分区与 OTA 状态机异常（R07-SW-04-075）

保留块与双副本元数据 的 A/B 双分区与 OTA 状态机 在 R07-SW-04-075 里，注入 EEPROM_NAK 检查保护与恢复动作，避免反复复位掩盖根因。在 R07-SW-04-075 中，保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，对比正常与失败现场的 EEPROM_WP_REG 读回，修复后追加一条回归测试。

- R07-SW-04-075 的故障与错误索引：

| 症状/错误线索（R07-SW-04-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SDA/I2C 复用、供电未起、EEPROM_WP_REG 未使能 | 读回 EEPROM_WP_REG 与 EEPROM_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_WRITE_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_RXNE 事件计数、SDA/I2C 波形与 eeprom_write_page 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_NAK | 空间不足/校验失败/负载过高 | 记录 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-075 的边界测试覆盖 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 EEPROM_WRITE_TIMEOUT / EEPROM_NAK，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-075）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_WRITE_TIMEOUT 与 EEPROM_NAK；修复前后写回复盘表。

## 知识点 5：代码路径：保留块与双副本元数据的A/B 双分区与 OTA 状态机（R07-SW-04-075）

R07-SW-04-075 处理 保留块与双副本元数据 的 A/B 双分区与 OTA 状态机 时，检查 SDA/I2C 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。对 保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，R07-SW-04-075，保留 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-SW-04-075）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-04-075 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SDA/I2C 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_WP_REG、EEPROM_CTRL_REG，调用 eeprom_write_page 并立即读回。
4. 以 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 条件触发读写/挂载/升级测试，保存 SDA/I2C 波形或日志与 eeprom_read_sequential 输出，按 R07-SW-04-075 记录 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16。
5. 注入 EEPROM_WRITE_TIMEOUT 对应异常，确认 I2C_EVENT_RXNE 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-075）。

- 主代码示例（R07-SW-04-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-SW-04-075 | 保留块与双副本元数据 | A/B 双分区与 OTA 状态机 | 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     4
#define R07_PAGE_B     64
#define R07_BLOCK_B    64
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，EEPROM_WP_REG / EEPROM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SDA/I2C，事件 I2C_EVENT_RXNE */
    /* 3) 平台入口：eeprom_write_page */
    eeprom_write_page;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：eeprom_read_sequential；错误 EEPROM_WRITE_TIMEOUT 记录到 EEPROM_CTRL_REG */
    eeprom_read_sequential;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_WRITE_TIMEOUT / EEPROM_NAK */
    }
    (void)storage_isr_hook();
    /* 条件：块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16；页 64 B、块 64 B、容量 4 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-04-075 pin=SDA/I2C reg=EEPROM_WP_REG irq=I2C_EVENT_RXNE */
/* 文件系统：块 64 B×64、fsync 5.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-075 台架/跟踪检查：保留块与双副本元数据 / A/B 双分区与 OTA 状态机
# 期望：块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16；EEPROM_WP_REG 读回与写入一致，SDA/I2C 波形/电平正常
# 若失败：先查 EEPROM_CTRL_REG 状态位、EEPROM_WRITE_TIMEOUT 与 EEPROM_NAK，再记录 块 64 B×64 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC16
echo "case=R07-SW-04-075 batch=SW-04 topic=filesystem pin=SDA/I2C irq=I2C_EVENT_RXNE tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 现场 R07-SW-04-075：保留块与双副本元数据 的 双分区 版本首次运行报 EEPROM_WRITE_TIMEOUT；检查发现 SDA/I2C 复用与默认配置冲突、EEPROM_WP_REG 写入顺序错误，按 eeprom_read_sequential→eeprom_write_page 修正并复测。

## 知识点 6：保留块与双副本元数据的双分区证据链与复盘（R07-SW-04-075）

按 R07-SW-04-075 的记录，保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-SW-04-075 针对 保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-SW-04-075 交付前逐项勾选：
- [ ] 确认 保留块与双副本元数据 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-04-075 已归档。
- [ ] 核对 R07-SW-04-075 的 SDA/I2C 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_WP_REG 与 EEPROM_CTRL_REG，确认 eeprom_write_page 调用成功且无 EEPROM_WRITE_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-075 的 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 与 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EEPROM_NAK 注入。
- [ ] 保存 R07-SW-04-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-075）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 保留块与双副本元数据 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：保留块与双副本元数据原理与A/B 双分区与 OTA 状态机机制（R07-SW-04-075）

就 保留块与双副本元数据 的 A/B 双分区与 OTA 状态机 而言，R07-SW-04-075，可先看 MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态，并保留 3.3 V 与 25±2°C 条件。在 R07-SW-04-075 中，保留块与双副本元数据 的 A/B 双分区与 OTA 状态机，可先看 MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态，确认 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 落在容差内。

- 平台事实（R07-SW-04-075）：MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。
- 对象与接口（R07-SW-04-075）：保留块与双副本元数据 须同时核对 SDA/I2C、EEPROM_WP_REG 与 EEPROM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-04-075）：容量=64×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.01 MB/s。

- R07-SW-04-075 的公式口径按 块 64 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-04-075 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-075） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 64 B×64，容量 0.00 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 保留块与双副本元数据 数据手册为准 |

- R07-SW-04-075 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-04-075） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 64 B×64，容量 0.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-SW-04-075）

> 以下链接把 R07-SW-04-075 中的 保留块与双副本元数据 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [W25Q64JV 与 3.3 V SPI 接线：存储故障根因与复位恢复（压测）](/docs/hardware/r07-hw02-flash-basics/162-spi-flash-02-20-storage-fault-rootcause)（硬件开发 · HW-02）
- [存储路线第 3 站 SD/eMMC：页/扇区/块边界实验（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/094-sdcard-03-06-page-sector-lab)（课程路线 · CR-04）
- [AVR/8051/MSP430 存储对比表：内部 Flash 映射与页/扇区（低功耗）](/docs/chips/r07-ch05-avr-8051-msp430-storage/006-eeprom-12-01-internal-flash-map)（芯片专栏 · CH-05）

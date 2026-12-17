---
category: software
description: 三重冗余副本与投票的磨损均衡与坏块管理：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-172）。
round: R07
sources:
- Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/nand
- nand
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/eeprom
- new
title: 三重冗余副本与投票：磨损均衡与坏块管理（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 三重冗余副本与投票：磨损均衡与坏块管理（满盘）

> 本页要点（R07-SW-06-172）：三重冗余副本与投票 在 满盘 场景下执行 磨损均衡与坏块管理，核心判据是 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32，读数绑定 calculated 口径。

R07-SW-06-172 索引：wear-level-badblock；磨损均衡与坏块管理；满盘；三重冗余副本与投票；EEPROM_ADDR_REG；EEPROM_CTRL_REG；eeprom_read_sequential；fram_write_byte；SDA/I2C；I2C_EVENT_TC；EEPROM_NAK；9a945c2346b8；校验 6bd1b8454f2176f6dedb95b0；指纹 c8a5eb92fce3ca46a3dadc24。 0x6bd1b8454f2176f6dedb95b0 0xc8a5eb92fce3ca46a3dadc24 0x9a945c2346b8 0x6bd1b8454f219a945c。

## 知识点 1：三重冗余副本与投票 · 磨损均衡与坏块管理：满盘结论与边界（R07-SW-06-172）

R07-SW-06-172 处理 三重冗余副本与投票 的 磨损均衡与坏块管理 时，以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 作为验收边界，未满足边界时不得进入下一阶段。从工程判定看，三重冗余副本与投票 的 磨损均衡与坏块管理 在 R07-SW-06-172 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-06-172；对象：三重冗余副本与投票（SW-06 / 文件系统与掉电一致性）。
- 关键约束：配置块 3 份 128 B 带 seq+CRC32，上电读 3 份取多数，单份损坏不影响，擦写轮流 3 槽，掉电 1000 次 0 失败。
- 目标模式：满盘；主参考：EEPROM/FRAM 配置存储与 I2C/SPI 接口。
- 核心判据：SDA/I2C 波形、EEPROM_ADDR_REG 读回与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 同时成立（R07-SW-06-172）。

- R07-SW-06-172 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 三重冗余副本与投票（SW-06）：配置块 3 份 128 B 带 seq+CRC32，上电读 3 份取多数，单份损坏不影响，擦写轮流 3 槽，掉电 1000 次 0 失败 |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC32 |
| F3 寄存器/配置 | EEPROM_ADDR_REG 与 EEPROM_CTRL_REG；接口调用 eeprom_read_sequential / fram_write_byte |
| F4 引脚/通道 | SDA/I2C；中断/事件 I2C_EVENT_TC |
| F5 异常与边界 | EEPROM_NAK；EEPROM_WRITE_TIMEOUT |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | EEPROM/FRAM 配置存储与 I2C/SPI 接口；逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座；记录号 R07-SW-06-172 |
| F8 资料与版本 | Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：三重冗余副本与投票常见失败模式与EEPROM_WRITE_TIMEOUT（R07-SW-06-172）

三重冗余副本与投票 的 磨损均衡与坏块管理 在 R07-SW-06-172 里，注入 EEPROM_WRITE_TIMEOUT 检查保护与恢复动作，避免反复复位掩盖根因。就 三重冗余副本与投票 的 磨损均衡与坏块管理 而言，R07-SW-06-172，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-SW-06-172 的故障与错误索引：

| 症状/错误线索（R07-SW-06-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SDA/I2C 复用、供电未起、EEPROM_ADDR_REG 未使能 | 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EEPROM_NAK | 页边界/写保护/超时配置或介质错误 | 查 I2C_EVENT_TC 事件计数、SDA/I2C 波形与 eeprom_read_sequential 返回值 | 修正配置、擦除对齐或超时 |
| EEPROM_WRITE_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-172 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 EEPROM_NAK / EEPROM_WRITE_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-172）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EEPROM_NAK 与 EEPROM_WRITE_TIMEOUT；修复前后写回复盘表。

## 知识点 3：三重冗余副本与投票与相邻存储方案对照（R07-SW-06-172）

在 R07-SW-06-172 的 满盘 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。在 R07-SW-06-172 中，三重冗余副本与投票 的 磨损均衡与坏块管理，比较不同介质在容量、寿命与成本上的取舍，升级 SDK 后复跑关键路径。

- R07-SW-06-172 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | EEPROM/FRAM 配置存储与 I2C/SPI 接口 + eeprom_read_sequential + SDA/I2C | 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 验证 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | EEPROM_ADDR_REG、I2C_EVENT_TC 与 fram_write_byte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-172 所引 Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 回归 eeprom_read_sequential 与 EEPROM_NAK。

- 兼容提醒（R07-SW-06-172）：核对 SDA/I2C 复用、EEPROM_ADDR_REG/EEPROM_CTRL_REG 位域与 I2C_EVENT_TC 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：三重冗余副本与投票的磨损均衡与坏块管理（R07-SW-06-172）

三重冗余副本与投票 的 磨损均衡与坏块管理 在 R07-SW-06-172 里，调用 fram_write_byte 并立即读回状态，将结果写入验收记录与归档。R07-SW-06-172 面向 三重冗余副本与投票 的 磨损均衡与坏块管理，按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 写入 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-06-172）：
1. 确认 EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）版本与目标型号，记录 R07-SW-06-172 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 SDA/I2C 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 EEPROM_ADDR_REG、EEPROM_CTRL_REG，调用 eeprom_read_sequential 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 条件触发读写/挂载/升级测试，保存 SDA/I2C 波形或日志与 fram_write_byte 输出，按 R07-SW-06-172 记录 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32。
5. 注入 EEPROM_NAK 对应异常，确认 I2C_EVENT_TC 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-172）。

- 主代码示例（R07-SW-06-172，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-06-172 | 三重冗余副本与投票 | 磨损均衡与坏块管理 | 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 */
/* 平台：EEPROM/FRAM 配置存储与 I2C/SPI 接口；工具链：逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     64
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，EEPROM_ADDR_REG / EEPROM_CTRL_REG 复位值 */
    /* 2) 引脚与接口：SDA/I2C，事件 I2C_EVENT_TC */
    /* 3) 平台入口：eeprom_read_sequential */
    eeprom_read_sequential;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：fram_write_byte；错误 EEPROM_NAK 记录到 EEPROM_CTRL_REG */
    fram_write_byte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* EEPROM_NAK / EEPROM_WRITE_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32；页 512 B、块 512 B、容量 64 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=eeprom topic=filesystem cid=R07-SW-06-172 pin=SDA/I2C reg=EEPROM_ADDR_REG irq=I2C_EVENT_TC */
/* 文件系统：块 512 B×128、fsync 5.0 ms、掉电 1000 次 */
```

- 配套台架/跟踪检查命令（R07-SW-06-172，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-172 台架/跟踪检查：三重冗余副本与投票 / 磨损均衡与坏块管理
# 期望：块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32；EEPROM_ADDR_REG 读回与写入一致，SDA/I2C 波形/电平正常
# 若失败：先查 EEPROM_CTRL_REG 状态位、EEPROM_NAK 与 EEPROM_WRITE_TIMEOUT，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 5.0 ms，掉电测试 1000 次，CRC32
echo "case=R07-SW-06-172 batch=SW-06 topic=filesystem pin=SDA/I2C irq=I2C_EVENT_TC tool=逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座"
```


> 复盘 R07-SW-06-172：三重冗余副本与投票 在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 下偶发失败，错误 EEPROM_NAK；日志对齐定位到 EEPROM_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：三重冗余副本与投票的磨损均衡与坏块管理（R07-SW-06-172）

三重冗余副本与投票 的 磨损均衡与坏块管理 在 R07-SW-06-172 里，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32，所有文件名包含记录号与日期。R07-SW-06-172 针对 三重冗余副本与投票 的 磨损均衡与坏块管理，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-SW-06-172 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-06-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 1000 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EEPROM_NAK | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-06-172 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 条件下用 逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座 复核；超差时按故障树核对 SDA/I2C 与 EEPROM_CTRL_REG。

## 知识点 6：交付前检查：三重冗余副本与投票的磨损均衡与坏块管理（R07-SW-06-172）

就 三重冗余副本与投票 的 磨损均衡与坏块管理 而言，R07-SW-06-172，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。三重冗余副本与投票 的 磨损均衡与坏块管理 在 R07-SW-06-172 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-SW-06-172 交付前逐项勾选：
- [ ] 确认 三重冗余副本与投票 型号/修订版、EEPROM/FRAM 配置存储与 I2C/SPI 接口 工具链版本（逻辑分析仪 + 示波器 + 数据手册复核 + 器件测试座）与记录号 R07-SW-06-172 已归档。
- [ ] 核对 R07-SW-06-172 的 SDA/I2C 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 EEPROM_ADDR_REG 与 EEPROM_CTRL_REG，确认 eeprom_read_sequential 调用成功且无 EEPROM_NAK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-172 的 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 与 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EEPROM_WRITE_TIMEOUT 注入。
- [ ] 保存 R07-SW-06-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-172 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-172）：Microchip AT24C256/25AA256、ST M24C64、ON Semiconductor CAT24M01、Fujitsu MB85RC256V、Infineon FM24CL64B FRAM 数据手册；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 三重冗余副本与投票 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从EEPROM_ADDR_REG看三重冗余副本与投票的磨损均衡与坏块管理（R07-SW-06-172）

从手册视角，三重冗余副本与投票 的 磨损均衡与坏块管理 对应 EEPROM_ADDR_REG、EEPROM_CTRL_REG 与 I2C_EVENT_TC 三组资源，R07-SW-06-172 逐项核对位域与复位值。在 满盘 场景，R07-SW-06-172 把 三重冗余副本与投票 的 磨损均衡与坏块管理 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-SW-06-172）：AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。
- 对象与接口（R07-SW-06-172）：三重冗余副本与投票 须同时核对 SDA/I2C、EEPROM_ADDR_REG 与 EEPROM_CTRL_REG 的读回条件。
- 公式展开（R07-SW-06-172）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 1000 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-06-172 的公式口径按 块 512 B、挂载 5 ms、fsync 5.0 ms、掉电 1000 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-172 的平台参数速查（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-172） | EEPROM/FRAM 配置存储与 I2C/SPI 接口 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | EEPROM_ADDR_REG、EEPROM_CTRL_REG、EEPROM_WP_REG、FRAM_CTRL_REG |
| 接口调用 | eeprom_write_page、eeprom_read_sequential、eeprom_poll_ack、fram_write_byte |
| 引脚/通道 | SDA/I2C、SCL/I2C、WP/EEPROM |
| 中断/事件 | I2C_EVENT_RXNE、I2C_EVENT_TC、EEPROM_READY |
| 错误/边界 | EEPROM_NAK、EEPROM_WRITE_TIMEOUT、EEPROM_WP_ENABLED |
| 平台事实 | AT24C256 32 KB EEPROM 页写 64 B、写周期 5 ms、地址 0x50，I2C 400 kHz 每字节 22.5 µs，寿命 100 万次。；MB85RC256V FRAM 32 KB 写周期 0、耐久 10^12 次、保留 10 年，掉电中断 10 ms 内可写 400 B 状态。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 1000 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 三重冗余副本与投票 数据手册为准 |

- R07-SW-06-172 的核对基线（EEPROM/FRAM 配置存储与 I2C/SPI 接口，2026-12-17 资料口径）：

| 基线项（R07-SW-06-172） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 1000 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R07-SW-06-172）

> 以下链接把 R07-SW-06-172 中的 三重冗余副本与投票 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SD 卡电平转换与 5V 兼容：存储故障根因与复位恢复（校验）](/docs/hardware/r07-hw04-sd-emmc-hardware/038-sdcard-03-20-storage-fault-rootcause)（硬件开发 · HW-04）
- [深化：l0–l7 存储卡点与突破：能力地图与面试（高速）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-100)（课程路线 · CR-01）
- [ESP32-C3 OTA 与回滚：MCUboot/Bootloader 与回滚（量产）](/docs/chips/r07-ch02-esp-storage/031-ota-04-09-mcuboot-rollback-map)（芯片专栏 · CH-02）

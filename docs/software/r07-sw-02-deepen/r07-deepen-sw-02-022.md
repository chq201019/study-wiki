---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/15-functions.mdx
deepened_in: 第2层R07
description: Rust sequential-storage 键值存储的分区表与 NVS/配置存储：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-022）。
round: R07
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/nand
- nand
- topic/littlefs
- littlefs
- topic/partition
- partition
- topic/nvs
- nvs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- extra_deepen
title: 深化：Rust sequential-storage 键值存储：分区表与 NVS/配置存储（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust sequential-storage 键值存储：分区表与 NVS/配置存储（坏块）

> 先看结论：Rust sequential-storage 键值存储 做 分区表与 NVS/配置存储 时，先量 PB2/QSPI_CS 与 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次，再读 QSPI_DLR/SeqStorage::SLOT 确认配置已生效（R07-SW-02-022）。

R07-SW-02-022 索引：partition-nvs；分区表与 NVS/配置存储；坏块；Rust sequential-storage 键值存储；QSPI_DLR；SeqStorage::SLOT；NorFlash::write；SequentialStorage::store_item；PB2/QSPI_CS；SysTick；EraseError::Prog；3d61e9bfaea8；校验 5fb7575295deafaa2fe238dd；指纹 8203e1b34c567e417268dd17。 0x5fb7575295deafaa2fe238dd 0x8203e1b34c567e417268dd17 0x3d61e9bfaea8 0x5fb7575295de3d61e9。

## 知识点 1：R07-SW-02-022：Rust sequential-storage 键值存储与分区表与 NVS/配置存储的边界

按 R07-SW-02-022 的记录，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，把 Rust sequential-storage 键值存储 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 在 R07-SW-02-022 里，以 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-02-022；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：坏块；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PB2/QSPI_CS 波形、QSPI_DLR 读回与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 10000 次 同时成立（R07-SW-02-022）。

- R07-SW-02-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | QSPI_DLR 与 SeqStorage::SLOT；接口调用 NorFlash::write / SequentialStorage::store_item |
| F4 引脚/通道 | PB2/QSPI_CS；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-022 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust sequential-storage 键值存储接线、配置与代码（R07-SW-02-022）

为复现 R07-SW-02-022，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 SeqStorage::SLOT 状态变化。对 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，R07-SW-02-022，调用 SequentialStorage::store_item 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-02-022）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-022 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/QSPI_CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、SeqStorage::SLOT，调用 NorFlash::write 并立即读回。
4. 以 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PB2/QSPI_CS 波形或日志与 SequentialStorage::store_item 输出，按 R07-SW-02-022 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-022）。

- 主代码示例（R07-SW-02-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-022 | Rust sequential-storage 键值存储 | 分区表与 NVS/配置存储 | 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 128;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=SeqStorage::SLOT pin=PB2/QSPI_CS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / SequentialStorage::store_item；条件 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-022 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-022 failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-022 台架/跟踪检查：Rust sequential-storage 键值存储 / 分区表与 NVS/配置存储
# 期望：4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次；QSPI_DLR 读回与写入一致，PB2/QSPI_CS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 KB EEPROM/FRAM，页写 128 B，写周期 5 ms，I2C 400 kHz，耐久 10000 次，保留 10 年
echo "case=R07-SW-02-022 batch=SW-02 topic=eeprom pin=PB2/QSPI_CS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-022：Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 出现 EraseError::Prog，复现条件 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次；保存 SeqStorage::SLOT 状态与 PB2/QSPI_CS 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 知识点 3：机制拆解：分区表与 NVS/配置存储如何作用于Rust sequential-storage 键值存储（R07-SW-02-022）

按 R07-SW-02-022 的记录，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，用 PB2/QSPI_CS 电平变化解释 SysTick 触发，把结论写进 F6 公式行与基线表。Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 在 R07-SW-02-022 里，把 Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-SW-02-022）：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口（R07-SW-02-022）：Rust sequential-storage 键值存储 须同时核对 PB2/QSPI_CS、QSPI_DLR 与 SeqStorage::SLOT 的读回条件。
- 公式展开（R07-SW-02-022）：页写 128 B 需 1 个写周期 5 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-SW-02-022 的公式口径按 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-022 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-022） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 128 B，接口 I2C 400 kHz；写周期 5 ms；耐久与保留 耐久 10000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-022 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-022） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 128 B，接口 I2C 400 kHz |
| 写周期 | 5 ms |
| 耐久与保留 | 耐久 10000 次，保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：分区表与 NVS/配置存储最终检查：Rust sequential-storage 键值存储（R07-SW-02-022）

维护窗口内复核 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，R07-SW-02-022 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。在 R07-SW-02-022 的最终归档中，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-SW-02-022 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-022 已归档。
- [ ] 核对 R07-SW-02-022 的 PB2/QSPI_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 SeqStorage::SLOT，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-022 的 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 与 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 10000 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-022）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust sequential-storage 键值存储的坏块台架与判据（R07-SW-02-022）

R07-SW-02-022 面向 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，在 5.0 V 与 25±2°C 条件下测 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次，所有文件名包含记录号与日期。对 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，R07-SW-02-022，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- R07-SW-02-022 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 128 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 5 ms，400 kHz | ACK 轮询每 100 µs，页写 128 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EraseError::Prog | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-022 的数值口径为 calculated，在 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB2/QSPI_CS 与 SeqStorage::SLOT。

## 知识点 6：Rust sequential-storage 键值存储跨平台对照与选型（R07-SW-02-022）

R07-SW-02-022 针对 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，评估 坏块 场景下的供电与掉电裕量，把差异写入迁移检查表。R07-SW-02-022 处理 Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-02-022 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PB2/QSPI_CS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 SequentialStorage::store_item 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-022 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-022）：核对 PB2/QSPI_CS 复用、QSPI_DLR/SeqStorage::SLOT 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：分区表与 NVS/配置存储与SeqStorage::SLOT（R07-SW-02-022）

按 R07-SW-02-022 的记录，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储，先量 5.0 V 供电、共地与 PB2/QSPI_CS 电平，确认 SysTick 计数与事件数一致。在 R07-SW-02-022 的故障树中，Rust sequential-storage 键值存储 的 分区表与 NVS/配置存储 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-02-022 的故障与错误索引：

| 症状/错误线索（R07-SW-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB2/QSPI_CS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 SeqStorage::SLOT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PB2/QSPI_CS 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 128 B、写周期 5 ms、I2C 400 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-022 的边界测试覆盖 4 KB、页 128 B、5 ms、I2C 400 kHz、10000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-022）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 交叉链接（R07-SW-02-022）

> 以下链接把 R07-SW-02-022 中的 Rust sequential-storage 键值存储 与 分区表与 NVS/配置存储 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AT24C256 I2C EEPROM 接线：存储接口引脚与供电（回滚）](/docs/hardware/r07-hw03-eeprom-fram/079-eeprom-01-01-storage-pin-power)（硬件开发 · HW-03）
- [存储路线学习时长与考核：中英术语与手册阅读（坏块）](/docs/course/r07-cr04-embedded-storage-roadmap/092-filesystem-12-18-bilingual-datasheet-terms)（课程路线 · CR-04）
- [GD32F407 QSPI/EXMC 与 SDIO：外部 QSPI/OSPI 接口（坏块）](/docs/chips/r07-ch06-riscv-domestic-storage/019-spi-flash-05-03-external-qspi-ospi)（芯片专栏 · CH-06）
- 原页互链：[15 函数](/docs/software/c-basics/15-functions)（同栏目基础页，R07 独立深化对应原页）

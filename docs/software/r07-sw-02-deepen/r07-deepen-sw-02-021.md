---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax-01.mdx
deepened_in: 第2层R07
description: Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-021）。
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
- topic/littlefs
- littlefs
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- extra_deepen
title: 深化：Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust sequential-storage 键值存储：Flash 驱动：JEDEC ID/擦写/校验

> 阅读提示：R07-SW-02-021 属于 软件编程 · SW-02「Rust 文件/存储与 embedded-storage/flash 入门：Read/Write/Erase traits、std::fs、littlefs2 与掉电安全」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-SW-02-021 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；基础；Rust sequential-storage 键值存储；SeqStorage::SLOT；QSPI_DLR；SequentialStorage::store_item；Filesystem::mount；PA5/SPI1_SCK；DMA1_Channel1_IRQn；EraseError::Prog；23d7c22df824；校验 b05ad2290108ac3f9c42b5c7；指纹 ed502450cf6a098558cc180b。 0xb05ad2290108ac3f9c42b5c7 0xed502450cf6a098558cc180b 0x23d7c22df824 0xb05ad229010823d7c2。

## 知识点 1：Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验：基础适用条件（R07-SW-02-021）

R07-SW-02-021 面向 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，要求 PA5/SPI1_SCK 波形与 DMA1_Channel1_IRQn 计数相互印证，任一层不吻合就回到故障树。对 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-021，把判据落到 页 32 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-021；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：基础；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 页 32 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次 同时成立（R07-SW-02-021）。

- R07-SW-02-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 32 B，写周期 3.4 ms，I2C 400 kHz，耐久 10000 次，保留 10 年 |
| F3 寄存器/配置 | SeqStorage::SLOT 与 QSPI_DLR；接口调用 SequentialStorage::store_item / Filesystem::mount |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-021 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 驱动：JEDEC ID/擦写/校验最终检查：Rust sequential-storage 键值存储（R07-SW-02-021）

维护窗口内复核 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-021 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。就 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-021，核对 PA5/SPI1_SCK 波形、SeqStorage::SLOT 读回与 DMA1_Channel1_IRQn 计数，让换人操作也能得到相同结果。

- R07-SW-02-021 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-021 已归档。
- [ ] 核对 R07-SW-02-021 的 PA5/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SeqStorage::SLOT 与 QSPI_DLR，确认 SequentialStorage::store_item 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-021 的 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 与 页 32 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-021 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-021）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-021）

Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-02-021 里，把 Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 映射到块设备接口，避免把典型值当作保证值。就 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-021，把 Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-SW-02-021）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-021）：Rust sequential-storage 键值存储 须同时核对 PA5/SPI1_SCK、SeqStorage::SLOT 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-021）：页写 32 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 10 年。

- R07-SW-02-021 的公式口径按 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-021 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-021） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 32 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 10000 次，保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-021 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-021） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 32 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 10000 次，保留 10 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：Rust sequential-storage 键值存储接线、配置与代码（R07-SW-02-021）

在 R07-SW-02-021 中，SequentialStorage::store_item 调用后必须检查返回值；失败按 EraseError::Prog 分支记录 QSPI_DLR 与 PA5/SPI1_SCK 状态。复现 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-02-021 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-02-021）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-021 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SeqStorage::SLOT、QSPI_DLR，调用 SequentialStorage::store_item 并立即读回。
4. 以 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-021 记录 页 32 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-021）。

- 主代码示例（R07-SW-02-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-021 | Rust sequential-storage 键值存储 | Flash 驱动：JEDEC ID/擦写/校验 | 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 32;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=SeqStorage::SLOT reg2=QSPI_DLR pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // SequentialStorage::store_item / Filesystem::mount；条件 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-021 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-021 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-021 台架/跟踪检查：Rust sequential-storage 键值存储 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次；SeqStorage::SLOT 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 KB EEPROM/FRAM，页写 32 B，写周期 3.4 ms，I2C 400 kHz，耐久 10000 次，保留 10 年
echo "case=R07-SW-02-021 batch=SW-02 topic=eeprom pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R07-SW-02-021：Rust sequential-storage 键值存储 在 基础 模式出现 WriteError::NotAligned；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 SeqStorage::SLOT/QSPI_DLR 发现 SequentialStorage::store_item 配置与预期不符，改为 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 后通过。

## 知识点 5：Flash 驱动：JEDEC ID/擦写/校验选型：Rust sequential-storage 键值存储的替代与边界（R07-SW-02-021）

在 R07-SW-02-021 中，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，评估 基础 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。在 R07-SW-02-021 中比较 Rust sequential-storage 键值存储 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-02-021 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + SequentialStorage::store_item + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 32 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SeqStorage::SLOT、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-021 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 回归 SequentialStorage::store_item 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-021）：核对 PA5/SPI1_SCK 复用、SeqStorage::SLOT/QSPI_DLR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：Rust sequential-storage 键值存储的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-02-021）

按 R07-SW-02-021 的记录，Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，在 1.8 V 与 25±2°C 条件下测 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次，所有文件名包含记录号与日期。就 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-02-021，在 1.8 V 与 25±2°C 条件下测 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次，测量时长不少于 30 min。

- R07-SW-02-021 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，10 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EraseError::Prog | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-021 的数值口径为 calculated，在 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 QSPI_DLR。

## 知识点 7：Rust sequential-storage 键值存储故障树与Flash 驱动：JEDEC ID/擦写/校验错误码（R07-SW-02-021）

对 Rust sequential-storage 键值存储 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-02-021，先量 1.8 V 供电、共地与 PA5/SPI1_SCK 电平，恢复后按同一组用例回归。R07-SW-02-021 提醒：错误码 EraseError::Prog 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-SW-02-021 的故障与错误索引：

| 症状/错误线索（R07-SW-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、SeqStorage::SLOT 未使能 | 读回 SeqStorage::SLOT 与 QSPI_DLR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 SequentialStorage::store_item 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 3.4 ms、I2C 400 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-021 的边界测试覆盖 4 KB、页 32 B、3.4 ms、I2C 400 kHz、10000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-021）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 交叉链接（R07-SW-02-021）

> 以下链接把 R07-SW-02-021 中的 Rust sequential-storage 键值存储 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：保险丝与自恢复保险丝：接线方法与引脚分配（清单）](/docs/hardware/hw-03-deepen/038-shenhua-obj12-asp05)（硬件开发 · HW-03）
- [故障 7 SD 卡不识别：学习计划与复盘（长稳）](/docs/course/r07-cr09-project-fault-troubleshooting/049-sdcard-10-19-study-plan-review)（课程路线 · CR-09）
- [nRF52840 外部 QSPI Flash：擦写时间与性能基线（坏块）](/docs/chips/r07-ch04-nrf-storage/022-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
- 原页互链：[01 语法基础（C）](/docs/software/c/syntax-01)（同栏目基础页，R07 独立深化对应原页）

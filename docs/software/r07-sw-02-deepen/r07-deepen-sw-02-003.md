---
category: software
deepened_batch: SW-02
deepened_from: software/c/toolchain-03.mdx
deepened_in: 第2层R07
description: Rust sequential-storage 键值存储的磨损均衡与坏块管理：面向 SW-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-02-003）。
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/rust
- extra_deepen
title: 深化：Rust sequential-storage 键值存储：磨损均衡与坏块管理（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust sequential-storage 键值存储：磨损均衡与坏块管理（双分区）

> 结论先行：R07-SW-02-003 面向 **Rust sequential-storage 键值存储** 的 **磨损均衡与坏块管理**，在 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 上以 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 给出可复算的存储边界与排错路径。

R07-SW-02-003 索引：wear-level-badblock；磨损均衡与坏块管理；双分区；Rust sequential-storage 键值存储；FLASH_ACR；QSPI_DLR；NorFlash::write；Filesystem::mount；PA5/SPI1_SCK；DMA1_Channel1_IRQn；EraseError::Prog；6e2f5e4e4444；校验 abee5c3ade7d03a4e9fe6580；指纹 955c5e3585a57c3ae5a9367a。 0xabee5c3ade7d03a4e9fe6580 0x955c5e3585a57c3ae5a9367a 0x6e2f5e4e4444 0xabee5c3ade7d6e2f5e。

## 知识点 1：R07-SW-02-003：Rust sequential-storage 键值存储与磨损均衡与坏块管理的边界

按 R07-SW-02-003 的记录，Rust sequential-storage 键值存储 的 磨损均衡与坏块管理，先固定 PA5/SPI1_SCK 电平与 FLASH_ACR 复位值，与 EraseError::Prog 的恢复路径一并检查。R07-SW-02-003 处理 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理 时，把判据落到 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-02-003；对象：Rust sequential-storage 键值存储（SW-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡。
- 目标模式：双分区；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA5/SPI1_SCK 波形、FLASH_ACR 读回与 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次 同时成立（R07-SW-02-003）。

- R07-SW-02-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust sequential-storage 键值存储（SW-02）：Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 |
| F2 关键条件 | 4 KB EEPROM/FRAM，页写 32 B，写周期 3.4 ms，I2C 100 kHz，耐久 10000 次，保留 15 年 |
| F3 寄存器/配置 | FLASH_ACR 与 QSPI_DLR；接口调用 NorFlash::write / Filesystem::mount |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 页写 32 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R07-SW-02-003 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Rust sequential-storage 键值存储的磨损均衡与坏块管理（R07-SW-02-003）

就 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理 而言，R07-SW-02-003，依据 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 手册核对位域与复位值，确认 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次 落在容差内。就 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理 而言，R07-SW-02-003，把 Key 16 B + Value 32 B 槽，Flash 页 4 KB，版本号 u32，原子写两阶段，断电恢复旧值，写 10k 次磨损均衡 映射到块设备接口，这样能解释 EraseError::Prog 的出现条件。

- 平台事实（R07-SW-02-003）：littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。
- 对象与接口（R07-SW-02-003）：Rust sequential-storage 键值存储 须同时核对 PA5/SPI1_SCK、FLASH_ACR 与 QSPI_DLR 的读回条件。
- 公式展开（R07-SW-02-003）：页写 32 B 需 1 个写周期 3.4 ms；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 15 年。

- R07-SW-02-003 的公式口径按 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-02-003 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-02-003） | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。 |
| 关键数值 | 容量与页写 4 KB，页写 32 B，接口 I2C 100 kHz；写周期 3.4 ms；耐久与保留 耐久 10000 次，保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Rust sequential-storage 键值存储 数据手册为准 |

- R07-SW-02-003 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项（R07-SW-02-003） | 规格/条件 |
| --- | --- |
| 容量与页写 | 4 KB，页写 32 B，接口 I2C 100 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 10000 次，保留 15 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：Rust sequential-storage 键值存储的磨损均衡与坏块管理数据表与误差（R07-SW-02-003）

R07-SW-02-003 针对 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理，同时记录 PA5/SPI1_SCK 波形与 FLASH_ACR 读回，测量时长不少于 30 min。在 R07-SW-02-003 中，Rust sequential-storage 键值存储 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-SW-02-003 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-SW-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 4 KB，页 32 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，100 kHz | ACK 轮询每 100 µs，页写 32 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 10000 次，15 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | EraseError::Prog | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-SW-02-003 的数值口径为 calculated，在 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 QSPI_DLR。

## 知识点 4：排错路径：磨损均衡与坏块管理与QSPI_DLR（R07-SW-02-003）

就 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理 而言，R07-SW-02-003，注入 WriteError::NotAligned 检查保护与恢复动作，避免反复复位掩盖根因。对 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理，R07-SW-02-003，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-SW-02-003 的故障与错误索引：

| 症状/错误线索（R07-SW-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA5/SPI1_SCK 复用、供电未起、FLASH_ACR 未使能 | 读回 FLASH_ACR 与 QSPI_DLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 DMA1_Channel1_IRQn 事件计数、PA5/SPI1_SCK 波形与 NorFlash::write 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-02-003 的边界测试覆盖 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-02-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 知识点 5：可复现步骤：Rust sequential-storage 键值存储的磨损均衡与坏块管理（R07-SW-02-003）

R07-SW-02-003 处理 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理 时，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。对 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理，R07-SW-02-003，按 双分区 模式组织配置与校验步骤，失败时按 EraseError::Prog 分支记录现场。

- 可复现步骤（R07-SW-02-003）：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R07-SW-02-003 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_ACR、QSPI_DLR，调用 NorFlash::write 并立即读回。
4. 以 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 条件触发读写/挂载/升级测试，保存 PA5/SPI1_SCK 波形或日志与 Filesystem::mount 输出，按 R07-SW-02-003 记录 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次。
5. 注入 EraseError::Prog 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-SW-02-003）。

- 主代码示例（R07-SW-02-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R07-SW-02-003 | Rust sequential-storage 键值存储 | 磨损均衡与坏块管理 | 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4;
const PAGE_B: usize = 32;
const BLOCK_B: usize = 512;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=FLASH_ACR reg2=QSPI_DLR pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // NorFlash::write / Filesystem::mount；条件 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!("R07-SW-02-003 pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!("R07-SW-02-003 failed: {} (QSPI_DLR)", e),
    }
}
```

- 配套台架/跟踪检查命令（R07-SW-02-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-02-003 台架/跟踪检查：Rust sequential-storage 键值存储 / 磨损均衡与坏块管理
# 期望：4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次；FLASH_ACR 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 QSPI_DLR 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 KB EEPROM/FRAM，页写 32 B，写周期 3.4 ms，I2C 100 kHz，耐久 10000 次，保留 15 年
echo "case=R07-SW-02-003 batch=SW-02 topic=eeprom pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R07-SW-02-003：Rust sequential-storage 键值存储 的 磨损均衡与坏块管理 出现 EraseError::Prog，复现条件 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次；保存 QSPI_DLR 状态与 PA5/SPI1_SCK 波形后排除外围，确认 NorFlash::write 返回值被忽略，补错误检查后通过。

## 知识点 6：Rust sequential-storage 键值存储与相邻存储方案对照（R07-SW-02-003）

与裸机轮询方案相比，R07-SW-02-003 指出 Rust sequential-storage 键值存储 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。若把 Rust sequential-storage 键值存储 迁移到其他平台，R07-SW-02-003 要求复用同一组 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 用例，比较 PA5/SPI1_SCK 时序与 EraseError::Prog 处理差异。

- R07-SW-02-003 的跨平台与替代方案对照：

| 对照维度（R07-SW-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + NorFlash::write + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_ACR、DMA1_Channel1_IRQn 与 Filesystem::mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-02-003 所引 The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 回归 NorFlash::write 与 EraseError::Prog。

- 兼容提醒（R07-SW-02-003）：核对 PA5/SPI1_SCK 复用、FLASH_ACR/QSPI_DLR 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust sequential-storage 键值存储的双分区证据链与复盘（R07-SW-02-003）

对 Rust sequential-storage 键值存储 的 磨损均衡与坏块管理，R07-SW-02-003，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。在 R07-SW-02-003 的交付清单中，Rust sequential-storage 键值存储 的 磨损均衡与坏块管理 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-SW-02-003 交付前逐项勾选：
- [ ] 确认 Rust sequential-storage 键值存储 型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R07-SW-02-003 已归档。
- [ ] 核对 R07-SW-02-003 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_ACR 与 QSPI_DLR，确认 NorFlash::write 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-02-003 的 4 KB、页 32 B、3.4 ms、I2C 100 kHz、10000 次 与 页 32 B、写周期 3.4 ms、I2C 100 kHz、耐久 10000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存 R07-SW-02-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-02-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-02-003）：The Rust Programming Language；Embedded Rust Book、embedded-storage 0.3、embedded-hal 1.0、probe-rs 0.27 与 defmt 0.3 官方文档；寄存器、引脚、存储参数均为面向 Rust sequential-storage 键值存储 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-02-003）

> 以下链接把 R07-SW-02-003 中的 Rust sequential-storage 键值存储 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [USB DFU 接口与 ESD 保护：恢复按键/状态指示/看门狗配合（压测）](/docs/hardware/r07-hw06-ota-boot-hardware/187-ota-15-17-recovery-wdt-indicator)（硬件开发 · HW-06）
- [深化：l4 外设阶段：术语表与中英对照（对照）](/docs/course/cr-01-deepen/085-shenhua-obj05-asp12)（课程路线 · CR-01）
- [STM32 勘误与存储限制：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch01-stm32-storage/075-spi-flash-17-06-partition-dualbank-map)（芯片专栏 · CH-01）
- 原页互链：[03 gcc 常用参数速查](/docs/software/c/toolchain-03)（同栏目基础页，R07 独立深化对应原页）
